class Board < ApplicationRecord
  has_many :memberships, dependent: :destroy
  has_many :members, through: :memberships, source: :user
  has_many :cards, dependent: :destroy

  validates :name, presence: true
end
