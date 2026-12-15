class Card < ApplicationRecord
  belongs_to :board
  has_many :pins, dependent: :destroy

  validates :title, presence: true
end
