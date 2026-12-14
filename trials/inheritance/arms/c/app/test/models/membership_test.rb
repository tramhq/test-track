require "test_helper"

class MembershipTest < ActiveSupport::TestCase
  test "a person joins a board once" do
    assert_not boards(:commons).memberships.build(user: users(:mira)).valid?
  end

  test "manager is false unless set" do
    assert_not memberships(:mira_commons).manager?
    assert memberships(:lee_commons).manager?
  end
end
