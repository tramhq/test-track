require "test_helper"

class PinsControllerTest < ActionDispatch::IntegrationTest
  def titles
    css_select("#pins a.pin-title").map(&:text)
  end

  test "pin, see it on My pins, unpin" do
    sign_in_as users(:mira)

    post card_pin_path(cards(:map))
    assert_redirected_to card_path(cards(:map))

    get pins_path
    assert_equal %w[Map], titles

    delete card_pin_path(cards(:map))
    get pins_path
    assert_empty titles
    assert_select "p", "No pins."
  end

  test "pinning twice keeps one pin" do
    sign_in_as users(:mira)
    2.times { post card_pin_path(cards(:map)) }
    assert_equal 1, users(:mira).pins.count
  end

  test "cannot pin a card the person cannot open" do
    cards(:signal).update!(board: boards(:studio))
    sign_in_as users(:mira)
    post card_pin_path(cards(:signal))
    assert_response :not_found
    assert_empty users(:mira).pins
  end

  test "pins survive signing out and in again" do
    post session_path, params: { email_address: "mira@example.test", password: "password" }
    post card_pin_path(cards(:map))
    delete session_path

    post session_path, params: { email_address: "mira@example.test", password: "password" }
    get pins_path
    assert_equal %w[Map], titles
  end

  test "two people in separate sessions keep separate lists" do
    mira = open_session
    jules = open_session
    mira.post session_path, params: { email_address: "mira@example.test", password: "password" }
    jules.post session_path, params: { email_address: "jules@example.test", password: "password" }

    mira.post card_pin_path(cards(:signal))
    jules.post card_pin_path(cards(:signal))
    jules.post card_pin_path(cards(:tide))
    mira.delete card_pin_path(cards(:signal))

    mira.get pins_path
    assert_empty mira.css_select("#pins a.pin-title")
    jules.get pins_path
    assert_equal %w[Tide Signal], jules.css_select("#pins a.pin-title").map(&:text)
  end
end
