# Invented people, boards and cards for trying the app.
# Every seeded person signs in with the password "pins-demo-1".
# Safe to run more than once.

PASSWORD = "pins-demo-1"

people = {
  "Ada"   => "ada@example.test",
  "Bruno" => "bruno@example.test",
  "Cleo"  => "cleo@example.test"
}.to_h do |name, email|
  user = User.find_or_initialize_by(email_address: email)
  user.update!(name: name, password: PASSWORD)
  [ name, user ]
end

boards = {
  "Garden"  => { members: %w[Ada Bruno Cleo], managers: %w[Cleo], cards: %w[Seeds Compost Fence] },
  "Kitchen" => { members: %w[Bruno Cleo],     managers: %w[Cleo], cards: %w[Bread Soup] }
}

boards.each do |name, spec|
  board = Board.find_or_create_by!(name: name)
  spec[:members].each do |person|
    membership = board.memberships.find_or_initialize_by(user: people.fetch(person))
    membership.update!(manager: spec[:managers].include?(person))
  end
  spec[:cards].each { |title| board.cards.find_or_create_by!(title: title) }
end
