class CardsController < ApplicationController
  def index
    @memberships = Current.user.memberships.includes(board: [ :cards, { memberships: :user } ]).order("boards.name")
  end

  def show
    @card = Current.user.visible_cards.find(params[:id])
    @pinned = Current.user.pins.exists?(card: @card)
    @move_targets = Current.user.manager_of?(@card.board) ? Current.user.managed_boards.where.not(id: @card.board_id).order(:name) : Board.none
  end
end
