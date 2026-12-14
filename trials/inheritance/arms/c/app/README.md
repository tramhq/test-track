# Pins

A small Rails app for personal pins on cards.

People sign in with an email address and a password. Each person belongs to
boards; some members are managers. Cards sit on one board. A person can open
any card on a board they belong to, pin it, and find it again on **My pins**,
newest first. My pins shows only cards the person can still open: if a card
moves to a board they are not on, or they are removed from its board, the card
drops out of the list. The pin itself is kept, so it shows again if access
comes back. One person's pins never change another person's list.

A manager can move a card to another board they also manage, and can remove a
member who is not a manager.

There is no sign-up screen. Accounts come from the seed or the console.

## Pages

| Path | What it is |
| --- | --- |
| `/session/new` | Sign in. |
| `/` and `/cards` | The cards you can open, by board. Managers also see the board's members, with a Remove button for each member who is not a manager. |
| `/cards/:id` | One card. Pin or Unpin. Managers see "Move to" with the other boards they manage. |
| `/pins` | My pins, newest first. Each has an Unpin button. |

## Code map

- `app/models/user.rb`: `visible_cards` (cards on the person's boards) and
  `visible_pins` (the My pins query).
- `app/controllers/cards/pins_controller.rb`: pin and unpin.
- `app/controllers/cards/moves_controller.rb`: a manager's move.
- `app/controllers/boards/memberships_controller.rb`: a manager's removal of a member.
- Tables: `users`, `sessions`, `boards`, `memberships` (with `manager`),
  `cards`, `pins` (one per person and card).

## Set up with invented data

Needs Ruby (see `.ruby-version`) and Bundler.

```sh
bundle install
bin/rails db:prepare   # creates storage/development.sqlite3, runs migrations and the seed
bin/rails server       # http://localhost:3000
```

`db/seeds.rb` makes three invented people. Their password is `pins-demo-1`.

| Person | Email | Boards |
| --- | --- | --- |
| Ada | ada@example.test | Garden |
| Bruno | bruno@example.test | Garden, Kitchen |
| Cleo | cleo@example.test | Garden, Kitchen (manager of both) |

Cards: Seeds, Compost and Fence on Garden; Bread and Soup on Kitchen.
Run `bin/rails db:seed` again at any time; it does not make duplicates.

To add a person from the console:

```sh
bin/rails runner 'User.create!(name: "Dana", email_address: "dana@example.test", password: "pins-demo-1")'
bin/rails runner 'Board.find_by!(name: "Garden").memberships.create!(user: User.find_by!(name: "Dana"))'
```

## Try pins with two people

Sessions are cookies, so use two separate browser sessions: one normal window
and one private window, or two different browsers.

1. Window 1: sign in as `bruno@example.test`. Open Garden's "Seeds" and press
   Pin. Open Kitchen's "Bread" and press Pin. My pins shows Bread, then Seeds.
2. Window 2: sign in as `ada@example.test`. Pin "Seeds" too. My pins shows Seeds.
3. Window 2: on My pins press Unpin on Seeds. Window 1's My pins still shows it.
4. Window 1: sign out and sign in again. Both pins are still there.
5. Sign window 2 in as `cleo@example.test` (a manager). Open "Seeds" and move
   it to Kitchen. Ada can no longer open it. Bruno still sees it (he is on
   Kitchen).
6. As Cleo, on Cards, press "Remove Bruno" under Kitchen. Bruno's My pins now
   shows nothing from Kitchen; his other pins stay.

## Run the tests

```sh
bin/rails test
```

The tests use fixtures in `test/fixtures` (Mira, Jules and Lee at
example.test, password `password`). They cover the My pins query, pin and
unpin, two people in separate sessions, signing in again, moves and removals.

## Run in production: one process, one SQLite file

The app runs as one Puma process. All data is in one SQLite file. There are
no background jobs, no cache server and no mail.

```sh
export RAILS_ENV=production
export SECRET_KEY_BASE=...                      # e.g. from `bin/rails secret`; keep it the same across restarts
export DATABASE_PATH=/var/lib/pins/pins.sqlite3 # default: storage/production.sqlite3
bundle config set --local without "development test"
bundle install
bin/rails assets:precompile
bin/rails db:prepare
bin/rails server -b 127.0.0.1 -p 3000
```

Production expects HTTPS in front of it (a proxy that terminates TLS) and
redirects plain HTTP. To run it on plain HTTP, for example on your own
machine, also set `RAILS_ASSUME_SSL=false RAILS_FORCE_SSL=false`.

Production makes no accounts. Create them with `bin/rails runner` as above,
or run `bin/rails db:seed` once to load the invented data.

Back up by copying the SQLite file while the server is stopped, or with
`sqlite3 pins.sqlite3 ".backup backup.sqlite3"` while it runs.

## Put in a new version

In this order, with the same environment variables as above:

1. Back up the SQLite file.
2. Get the new code (`git pull`, or unpack the new release in place).
3. `bundle install`
4. `bin/rails assets:precompile`
5. Stop the running server.
6. `bin/rails db:migrate`
7. Start the server again: `bin/rails server -b 127.0.0.1 -p 3000`.

Every migration can be taken back with `bin/rails db:rollback` if a release
has to be undone; restore the backup if data was lost.
