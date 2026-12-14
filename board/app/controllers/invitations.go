package controllers

import (
	"database/sql"
	"errors"
	"net/http"
	"slices"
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
	for _, field := range []string{"people", "link"} {
		if len(form[field]) > 1 || ctx.File(field) != nil {
			return ctx.TextStatus(http.StatusBadRequest, "Submit one number of people and one invite link.")
		}
	}
	// FormInt64 refuses a blank, a fraction, a word and a number too big
	// for int64 with one unexported error, which Tram answers with a plain
	// "Invalid form". The checks above leave it nothing else to refuse, so
	// any error here is a number the form does not take.
	people, err := ctx.FormInt64(form, "people", false)
	if err != nil {
		return inviteNotice(ctx, session, boardID, http.StatusUnprocessableEntity, models.InvitePeopleRule, 0)
	}
	// The form says which link its page showed, or that it showed none.
	_, err = models.SaveInviteLink(ctx, session.ID, boardID, form.Get("link"), people)
	var invalid app.Invalid
	switch {
	case errors.As(err, &invalid):
		// A refused number is not shown again. The sentence gives the rule.
		return inviteNotice(ctx, session, boardID, http.StatusUnprocessableEntity, invalid.Error(), 0)
	case errors.Is(err, sql.ErrNoRows):
		// Someone who does not manage the board and a manager whose page
		// was out of date both save nothing. Only the manager is told why.
		// The link may have changed through another manager or through
		// this manager's own earlier press. The form keeps the number
		// they sent, which is from 1 to 100.
		return inviteNotice(ctx, session, boardID, http.StatusConflict, models.InviteLinkChanged, people)
	case err != nil:
		return err
	}
	return ctx.Redirect(routes.BoardsPath() + "#board-" + formatID(boardID))
}

// inviteNotice answers an invite form that was not saved with the Boards
// page as it is now and a sentence at that board's form. The form's number
// is people, or where the board's form starts when people is 0. Anyone who
// does not manage the board gets the same 404 as before.
func inviteNotice(ctx *app.Context, session auth.Session, boardID int64, status int, notice string, people int64) error {
	boards, err := models.MyBoards(ctx, session.ID)
	if err != nil {
		return err
	}
	manages := func(board models.BoardAccess) bool { return board.ID == boardID && board.Manager }
	if !slices.ContainsFunc(boards, manages) {
		return sql.ErrNoRows
	}
	return ctx.HTMLStatus(status, pages.Boards(boards, boardID, notice, people, session.Email, session.FormToken))
}

// joinCookie carries a link through sign-in for a visitor who opened it
// signed out. Only the sign-in form receives it. Signing in uses it up and
// signing out clears it.
func joinCookie(ctx *app.Context, token string, maxAge int) *http.Cookie {
	return &http.Cookie{
		Name: "board_join", Value: token, Path: routes.SessionsPath(),
		MaxAge: maxAge, HttpOnly: true, Secure: !ctx.LoopbackHTTP(), SameSite: http.SameSiteLaxMode,
	}
}

// InvitesController shows the page an invite link opens.
type InvitesController struct{}

func (*InvitesController) Show(ctx *app.Context, token string) error {
	token = models.InviteTokenInCapitals(token)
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
	if errors.Is(err, app.Unauthorized) {
		// The session ended after the page was shown. Ask them to sign in
		// and come back to the link, as opening it signed out does. A form
		// that does not hold one well-formed code sets nothing to return to.
		// Tram's ctx.File finds no upload under a name that also has a
		// value, so one value is all this needs to check.
		form, err := ctx.Form()
		if token := models.InviteTokenInCapitals(form.Get("token")); err == nil && len(form["token"]) == 1 && models.InviteTokenLooksValid(token) {
			ctx.SetCookie(joinCookie(ctx, token, 3600))
		}
		return ctx.Redirect(routes.SessionsPath())
	}
	if err != nil {
		return err
	}
	form, err := ctx.Form()
	if err != nil {
		return err
	}
	// An upload alone leaves no value under its name, so this also refuses
	// a code sent as a file.
	if len(form["token"]) != 1 {
		return ctx.TextStatus(http.StatusBadRequest, "Submit one invite link.")
	}
	token := models.InviteTokenInCapitals(form.Get("token"))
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
	token := models.InviteTokenInCapitals(ctx.Cookie("board_join"))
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
	return models.InviteTokenLooksValid(models.InviteTokenInCapitals(ctx.Cookie("board_join")))
}
