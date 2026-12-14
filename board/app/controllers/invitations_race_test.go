package controllers_test

import (
	"crypto/rand"
	"fmt"
	"net/http"
	"net/url"
	"strconv"
	"sync"
	"testing"

	"example.com/board/routes"
	"github.com/tramhq/tram/auth"
)

// Board runs as two server processes on one SQLite file. People who open
// the link at the same moment, through either process, must not get past
// the number the manager chose.
func TestInviteLimitHoldsAcrossServerProcesses(t *testing.T) {
	a, maya, _ := newLiveApp(t)
	const places, visitors = 3, 10
	maya.post(routes.BoardsPath(), routes.BoardInviteLinksPath(a.Market.ID), url.Values{"people": {strconv.Itoa(places)}})
	invite, err := a.Market.Invitations().Last(a)
	if err != nil {
		t.Fatal(err)
	}
	type ready struct {
		p    *person
		form url.Values
	}
	var crowd []ready
	for i := range visitors {
		secret := rand.Text()
		account, err := auth.Create(a, fmt.Sprintf("visitor%d@example.test", i), secret, false)
		if err != nil {
			t.Fatal(err)
		}
		p := &person{t: t, app: a, url: a.url, account: account, secret: secret}
		if i%2 == 1 {
			p = p.through(a.other)
		}
		p.newBrowser().signIn(p)
		form := url.Values{"token": {invite.Token}, "_csrf": {p.token(routes.InvitePath(invite.Token))}}
		crowd = append(crowd, ready{p, form})
	}
	before, _ := a.Market.Memberships().All(a)

	start := make(chan struct{})
	statuses := make([]int, visitors)
	errs := make([]error, visitors)
	var wg sync.WaitGroup
	for i, r := range crowd {
		wg.Go(func() {
			<-start
			response, err := r.p.browser.PostForm(r.p.url+routes.JoinsPath(), r.form)
			if err != nil {
				errs[i] = err
				return
			}
			response.Body.Close()
			statuses[i] = response.StatusCode
		})
	}
	close(start)
	wg.Wait()

	joined, refused := 0, 0
	for i, status := range statuses {
		switch {
		case errs[i] != nil:
			t.Errorf("visitor %d: %v", i, errs[i])
		case status == http.StatusSeeOther:
			joined++
		case status == http.StatusNotFound:
			refused++
		default:
			t.Errorf("visitor %d: HTTP %d", i, status)
		}
	}
	after, err := a.Market.Memberships().All(a)
	if err != nil {
		t.Fatal(err)
	}
	invite, err = a.Market.Invitations().Last(a)
	if err != nil {
		t.Fatal(err)
	}
	if joined != places || refused != visitors-places || len(after)-len(before) != places || invite.Joins != places {
		t.Fatalf("%d joined, %d refused, %d new members, %d counted; want %d places", joined, refused, len(after)-len(before), invite.Joins, places)
	}
}
