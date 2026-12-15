require "test_helper"

class CardsControllerTest < ActionDispatch::IntegrationTest
  test "signing in is required" do
    get cards_path
    assert_redirected_to new_session_path
  end

  test "index lists cards on the person's boards" do
    cards(:signal).update!(board: boards(:studio))
    sign_in_as users(:mira)

    get cards_path
    assert_response :success
    assert_select "ul.cards a", text: "Map"
    assert_select "ul.cards a", text: "Signal", count: 0
  end

  test "show opens a card on the person's board" do
    sign_in_as users(:mira)
    get card_path(cards(:map))
    assert_response :success
    assert_select "h1", "Map"
  end

  test "show refuses a card the person cannot open" do
    cards(:signal).update!(board: boards(:studio))
    sign_in_as users(:mira)
    get card_path(cards(:signal))
    assert_response :not_found
  end

  test "a manager sees the move form and the remove buttons" do
    sign_in_as users(:lee)
    get card_path(cards(:signal))
    assert_select "select[name=board_id] option", text: "Studio"

    get cards_path
    assert_select "button", text: "Remove Jules"
  end

  test "a member sees neither" do
    sign_in_as users(:jules)
    get card_path(cards(:signal))
    assert_select "select", count: 0

    get cards_path
    assert_select "button", text: /Remove/, count: 0
  end
end
