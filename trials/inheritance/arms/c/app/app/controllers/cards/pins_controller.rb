class Cards::PinsController < ApplicationController
  before_action :set_card

  def create
    Current.user.pins.create_or_find_by!(card: @card)
    redirect_back_or_to @card, notice: "Pinned."
  end

  def destroy
    Current.user.pins.where(card: @card).destroy_all
    redirect_back_or_to pins_path, notice: "Unpinned.", status: :see_other
  end

  private
    def set_card
      @card = Current.user.visible_cards.find(params[:card_id])
    end
end
