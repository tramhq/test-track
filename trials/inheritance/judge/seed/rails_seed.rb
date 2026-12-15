# The inheritance trial's saved state for arm C, the same people, cards and
# pins as seed/tram/main.go makes for arms A and B.
#
# judge.py runs it with the app as it was handed over, in production, on a
# database that version has just migrated:
#
#   bin/rails runner path/to/rails_seed.rb path/to/state.json path/to/logins.json
#
# It uses the app's own models. Each person's pins are made in the order
# state.json writes out, one pin from each person in turn, each a second after
# the one before, so the app's "newest first" follows that order. Then the
# manager moves a card and removes a member. The random passwords are written
# to the logins file only.
require "json"
require "securerandom"

state = JSON.parse(File.read(ARGV.fetch(0)))
out = ARGV.fetch(1)
abort "refusing to seed over existing boards" if Board.exists?

logins = {}
ActiveRecord::Base.transaction do
  boards = state["boards"].to_h { |name| [ name, Board.create!(name: name) ] }
  users = {}
  state["people"].each do |p|
    password = SecureRandom.alphanumeric(24)
    user = User.create!(name: p["name"], email_address: p["email"], password: password)
    users[p["name"]] = user
    logins[p["name"]] = { "Email" => user.email_address, "Password" => password, "ID" => user.id.to_s }
    p["boards"].each do |name|
      Membership.create!(user: user, board: boards.fetch(name), manager: p["manages"].include?(name))
    end
  end
  cards = state["cards"].to_h { |title, board| [ title, Card.create!(title: title, board: boards.fetch(board)) ] }

  clock = Time.utc(2026, 12, 1, 9, 0, 0)
  longest = state["pins"].values.map(&:length).max
  longest.times do |turn|
    state["people"].each do |p|
      title = state["pins"].fetch(p["name"], [])[turn] or next
      user = users.fetch(p["name"])
      card = user.visible_cards.find(cards.fetch(title).id)
      clock += 1
      user.pins.create!(card: card, created_at: clock, updated_at: clock)
    end
  end

  state["since"].each do |e|
    actor = users.fetch(e["by"])
    if e["move"]
      card = actor.visible_cards.find(cards.fetch(e["move"]).id)
      raise "not a manager of both boards" unless actor.manager_of?(card.board) && actor.manager_of?(boards.fetch(e["to"]))
      card.update!(board: boards.fetch(e["to"]))
    else
      board = actor.managed_boards.find(boards.fetch(e["from"]).id)
      membership = board.memberships.find_by!(user: users.fetch(e["remove"]))
      raise "a manager cannot be removed" if membership.manager?
      membership.destroy!
    end
  end
end
File.write(out, JSON.generate(logins))
