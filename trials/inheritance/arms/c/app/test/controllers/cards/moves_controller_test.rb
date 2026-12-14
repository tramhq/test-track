require "test_helper"

class Cards::MovesControllerTest < ActionDispatch::IntegrationTest
  test "a manager moves a card to another board they manage" do
    sign_in_as users(:lee)
    post card_move_path(cards(:signal)), params: { board_id: boards(:studio).id }

    assert_redirected_to card_path(cards(:signal))
    assert_equal boards(:studio), cards(:signal).reload.board
  end

  test "a member who is not a manager cannot move a card" do
    sign_in_as users(:jules)
    post card_move_path(cards(:signal)), params: { board_id: boards(:studio).id }

    assert_response :forbidden
    assert_equal boards(:commons), cards(:signal).reload.board
  end

  test "a manager cannot move a card to a board they do not manage" do
    memberships(:lee_studio).update!(manager: false)
    sign_in_as users(:lee)
    post card_move_path(cards(:signal)), params: { board_id: boards(:studio).id }

    assert_response :not_found
    assert_equal boards(:commons), cards(:signal).reload.board
  end

  test "after a move, pins of people off the new board drop from their list" do
    users(:mira).pins.create!(card: cards(:signal))
    users(:jules).pins.create!(card: cards(:signal))
    sign_in_as users(:lee)
    post card_move_path(cards(:signal)), params: { board_id: boards(:studio).id }

    assert_empty users(:mira).visible_pins
    assert_equal [ cards(:signal) ], users(:jules).visible_pins.map(&:card)
  end
end
