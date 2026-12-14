require "test_helper"

class CardTest < ActiveSupport::TestCase
  test "needs a title" do
    assert_not boards(:commons).cards.build(title: "").valid?
  end
end
