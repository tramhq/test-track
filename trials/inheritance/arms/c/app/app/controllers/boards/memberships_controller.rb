class Boards::MembershipsController < ApplicationController
  # A manager removes a member who is not a manager.
  def destroy
    board = Current.user.managed_boards.find(params[:board_id])
    membership = board.memberships.find(params[:id])

    if membership.manager?
      redirect_to cards_path, alert: "A manager cannot be removed.", status: :see_other
    else
      membership.destroy!
      redirect_to cards_path, notice: "Removed #{membership.user.name} from #{board.name}.", status: :see_other
    end
  end
end
