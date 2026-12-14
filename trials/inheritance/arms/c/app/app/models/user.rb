class User < ApplicationRecord
  has_secure_password
  has_many :sessions, dependent: :destroy
  has_many :memberships, dependent: :destroy
  has_many :boards, through: :memberships
  has_many :pins, dependent: :destroy

  normalizes :email_address, with: ->(e) { e.strip.downcase }

  validates :email_address, presence: true, uniqueness: true
  validates :name, presence: true

  # Cards this person can open right now: cards on a board they belong to.
  def visible_cards
    Card.where(board_id: memberships.select(:board_id))
  end

  # My pins, newest first, limited to cards this person can still open.
  # Pins on cards they can no longer open are kept, just not shown.
  def visible_pins
    pins.where(card_id: visible_cards.select(:id)).includes(card: :board).order(created_at: :desc, id: :desc)
  end

  def manager_of?(board)
    memberships.exists?(board: board, manager: true)
  end

  def managed_boards
    boards.where(memberships: { manager: true })
  end
end
