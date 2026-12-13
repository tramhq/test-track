package controllers

import (
	"example.com/board/app/views/pages"
	"github.com/tramhq/tram/app"
)

type PagesController struct{}

func (c *PagesController) Index(ctx *app.Context) error {
	return ctx.HTML(pages.Index())
}
