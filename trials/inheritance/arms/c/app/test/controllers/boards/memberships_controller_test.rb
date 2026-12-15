require "test_helper"

class Boards::MembershipsControllerTest < ActionDispatch::IntegrationTest
  test "a manager removes a member who is not a manager" do
    sign_in_as users(:lee)
    delete board_membership_path(boards(:studio), memberships(:jules_studio))

    assert_redirected_to cards_path
    assert_not Membership.exists?(memberships(:jules_studio).id)
  end

  test "a manager cannot remove a manager" do
    memberships(:mira_commons).update!(manager: true)
    sign_in_as users(:lee)
    delete board_membership_path(boards(:commons), memberships(:mira_commons))

    assert Membership.exists?(memberships(:mira_commons).id)
  end

  test "a member who is not a manager cannot remove anyone" do
    sign_in_as users(:jules)
    delete board_membership_path(boards(:commons), memberships(:mira_commons))

    assert_response :not_found
    assert Membership.exists?(memberships(:mira_commons).id)
  end

  test "removal hides the board's cards from the removed member's pins and keeps their others" do
    cards(:signal).update!(board: boards(:studio))
    users(:jules).pins.create!(card: cards(:signal))
    users(:jules).pins.create!(card: cards(:tide))
    sign_in_as users(:lee)
    delete board_membership_path(boards(:studio), memberships(:jules_studio))

    assert_equal [ cards(:tide) ], users(:jules).visible_pins.map(&:card)
    assert_equal 2, users(:jules).pins.count
  end
end
