class PinsController < ApplicationController
  # My pins: newest first, only cards the person can still open.
  def index
    @pins = Current.user.visible_pins
  end
end
