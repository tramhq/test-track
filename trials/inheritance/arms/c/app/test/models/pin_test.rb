require "test_helper"

class PinTest < ActiveSupport::TestCase
  test "a person pins a card once" do
    users(:mira).pins.create!(card: cards(:map))
    duplicate = users(:mira).pins.build(card: cards(:map))

    assert_not duplicate.valid?
  end

  test "two people can pin the same card" do
    users(:mira).pins.create!(card: cards(:map))

    assert users(:jules).pins.build(card: cards(:map)).valid?
  end
end
