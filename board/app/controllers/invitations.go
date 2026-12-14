package controllers

import (
	"errors"
	"net/http"
	"strconv"

	"example.com/board/app/models"
	"example.com/board/app/views/pages"
	"example.com/board/routes"
	"github.com/tramhq/tram/app"
	"github.com/tramhq/tram/auth"
)

// A manager makes or replaces a board's invite link on the Boards page.
type InviteLinksController struct{}

func (*InviteLinksController) Create(ctx *app.Context, boardID int64) error {
	session, err := auth.Require(ctx)
	if err != nil {
		return err
	}
	form, err := ctx.Form()
	if err != nil {
		return err
	}
	people, err := ctx.FormInt64(form, "people", false)
	if err != nil {
		return err
	}
	if _, err := models.SaveInviteLink(ctx, session.ID, boardID, people); err != nil {
		return err
	}
	return ctx.Redirect(routes.BoardsPath() + "#board-" + formatID(boardID))
}

// joinCookie carries a link through sign-in for a visitor who opened it
// signed out. Only the sign-in form receives it.
func joinCookie(ctx *app.Context, token string, maxAge int) *http.Cookie {
	return &http.Cookie{
		Name: "board_join", Value: token, Path: routes.SessionsPath(),
		MaxAge: maxAge, HttpOnly: true, Secure: !ctx.LoopbackHTTP(), SameSite: http.SameSiteLaxMode,
	}
}

// InvitesController shows the page an invite link opens.
type InvitesController struct{}

func (*InvitesController) Show(ctx *app.Context, token string) error {
	session, err := auth.Require(ctx)
	if errors.Is(err, app.Unauthorized) {
		// Come back here after signing in.
		if models.InviteTokenLooksValid(token) {
			ctx.SetCookie(joinCookie(ctx, token, 3600))
		}
		return ctx.Redirect(routes.SessionsPath())
	}
	if err != nil {
		return err
	}
	board, status, err := models.InviteForVisitor(ctx, session.ID, token)
	if err != nil {
		return err
	}
	return invitePage(ctx, http.StatusOK, board, status, token, session)
}

func invitePage(ctx *app.Context, okStatus int, board models.Board, status models.InviteStatus, token string, session auth.Session) error {
	code := okStatus
	if status == models.InviteUnusable {
		code = http.StatusNotFound
	}
	return ctx.HTMLStatus(code, pages.Invite(board, status == models.InviteOpen, status == models.InviteMember, token, session.Email, session.FormToken))
}

// JoinsController adds the signed-in visitor to the board behind a link.
type JoinsController struct{}

func (*JoinsController) Create(ctx *app.Context) error {
	session, err := auth.Require(ctx)
	if err != nil {
		return err
	}
	form, err := ctx.Form()
	if err != nil {
		return err
	}
	if len(form["token"]) != 1 || ctx.File("token") != nil {
		return ctx.TextStatus(http.StatusBadRequest, "Submit one invite link.")
	}
	token := form.Get("token")
	var board models.Board
	var status models.InviteStatus
	err = ctx.Transaction(func(tx *app.Tx) error {
		var err error
		board, status, err = models.JoinWithInvite(tx, session.ID, session.Email, token)
		return err
	})
	if err != nil {
		return err
	}
	if status != models.InviteOpen {
		// The link was replaced or filled up, or the visitor joined in
		// another tab. Say which instead of failing silently.
		return invitePage(ctx, http.StatusOK, board, status, token, session)
	}
	// Pins this account kept from an earlier membership show again.
	signalPins(ctx, session.ID)
	return ctx.Redirect(routes.BoardsPath() + "#board-" + formatID(board.ID))
}

func formatID(id int64) string { return strconv.FormatInt(id, 10) }

// afterSignIn sends a visitor who opened an invite link signed out back to
// it, once. Anyone else goes to the start page.
func afterSignIn(ctx *app.Context) string {
	token := ctx.Cookie("board_join")
	if token == "" {
		return "/"
	}
	ctx.SetCookie(joinCookie(ctx, "", -1))
	if !models.InviteTokenLooksValid(token) {
		return "/"
	}
	return routes.InvitePath(token)
}

// joiningAfterSignIn says whether the sign-in form should mention a link.
func joiningAfterSignIn(ctx *app.Context) bool {
	return models.InviteTokenLooksValid(ctx.Cookie("board_join"))
}
