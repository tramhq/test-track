package controllers_test

import (
	"testing"

	"example.com/board/apptest"
	"example.com/board/routes"
)

func TestWelcome(t *testing.T) {
	t.Parallel()
	apptest.New(t).Get(routes.PagesPath()).AssertContains("Welcome to Tram")
}
