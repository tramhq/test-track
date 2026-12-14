require "test_helper"

class UserTest < ActiveSupport::TestCase
  test "downcases and strips email_address" do
    user = User.new(email_address: " DOWNCASED@EXAMPLE.TEST ")
    assert_equal("downcased@example.test", user.email_address)
  end
end

class UserVisiblePinsTest < ActiveSupport::TestCase
  setup do
    @mira, @jules = users(:mira), users(:jules)
  end

  test "lists only the person's own pins, newest first" do
    @mira.pins.create!(card: cards(:map), created_at: 2.minutes.ago)
    @mira.pins.create!(card: cards(:signal), created_at: 1.minute.ago)
    @jules.pins.create!(card: cards(:tide))

    assert_equal %w[Signal Map], @mira.visible_pins.map { |pin| pin.card.title }
    assert_equal %w[Tide], @jules.visible_pins.map { |pin| pin.card.title }
  end

  test "hides a pin whose card moved to a board the person is not on, and keeps the pin" do
    @mira.pins.create!(card: cards(:signal))
    cards(:signal).update!(board: boards(:studio))

    assert_empty @mira.visible_pins
    assert_equal 1, @mira.pins.count
  end

  test "hides a pin once the person is removed from the board" do
    cards(:signal).update!(board: boards(:studio))
    @jules.pins.create!(card: cards(:signal))
    @jules.pins.create!(card: cards(:tide))
    memberships(:jules_studio).destroy!

    assert_equal %w[Tide], @jules.reload.visible_pins.map { |pin| pin.card.title }
  end
end
