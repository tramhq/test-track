require "test_helper"

class BoardTest < ActiveSupport::TestCase
  test "needs a name" do
    assert_not Board.new(name: "").valid?
  end
end
