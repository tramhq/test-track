class Cards::MovesController < ApplicationController
  # A manager moves a card to another board they also manage.
  def create
    card = Current.user.visible_cards.find(params[:card_id])
    return head :forbidden unless Current.user.manager_of?(card.board)

    target = Current.user.managed_boards.find(params.expect(:board_id))
    card.update!(board: target)
    redirect_to card, notice: "Moved to #{target.name}."
  end
end
