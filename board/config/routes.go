package config

import "github.com/tramhq/tram/route"

// Routes lists the public actions. Root redirects / to the collection.
var Routes = route.Map{
	{Name: "cards", Root: true, Only: route.Index | route.Show},
	{Name: "renames", Under: "cards", Only: route.Create, Form: true},
	{Name: "moves", Under: "cards", Only: route.Create, Form: true},
	{Name: "boards", Only: route.Index},
	{Name: "removals", Under: "boards", Only: route.Create, Form: true},
	{Name: "invite_links", Under: "boards", Segment: "invite-link", Only: route.Create, Form: true},
	{Name: "invites", Only: route.Show, Path: "/join/{token}"},
	{Name: "joins", Only: route.Create, Form: true},
	{Name: "personal_pins", Segment: "pins", Only: route.Index | route.Create, Form: true},
	{Name: "pin_versions", Segment: "pin-version", Only: route.Index},
	{Name: "sessions", Only: route.Index | route.Create, Form: true, Permit: []string{"email", "password"}},
	{Name: "passwords", Only: route.Index | route.Create, Form: true, Permit: []string{"email"}},
	{Name: "password_resets", Only: route.Index | route.Create, Form: true, Permit: []string{"code", "password", "confirmation"}},
	{Name: "sign_outs", Only: route.Create, Form: true},
}
