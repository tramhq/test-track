# Loaded by ../pins/replay-fizzy in the pinned application's SQLite test copy.
abort "Use the SQLite test environment" unless ENV["RAILS_ENV"] == "test" &&
  ENV["DATABASE_ADAPTER"] == "sqlite" &&
  ENV.values_at("DATABASE_URL", "PRIMARY_DATABASE_URL", "CABLE_DATABASE_URL").all?(&:nil?)
require "test_helper"

class TestTrackTitlesTest < ActionDispatch::IntegrationTest
  UPDATE = Card::BroadcastPinUpdatesJob
  CLEANUP = Board::CleanInaccessibleDataJob

  setup do
    sign_in_as :david
    @card = cards(:logo)
    @remaining = pins(:logo_kevin)
    @second = @card.pin_by(users(:jz))
    clear_enqueued_jobs
    assert_equal 2, @card.pins.accessible.count
    assert_empty tray(@remaining)
    assert_empty tray(@second)
  end

  test "the first rename creates a system watch and sends two replacements per reader" do
    assert_nil @card.watch_for(users(:system))
    rename "Print at noon"
    assert @card.watched_by?(users(:system))
    release(2)
    [ @remaining, @second ].each do |pin|
      assert_titles pin, "Print at noon", "Print at noon"
    end
  end

  test "the same edit with an existing system watch sends one replacement per reader" do
    @card.watch_by(users(:system))
    assert_enqueued_jobs 0, only: UPDATE
    rename "Print at noon"
    release(1)
    assert_titles @remaining, "Print at noon"
    assert_titles @second, "Print at noon"
  end

  test "membership changes while both pins still exist" do
    rename "Print at noon"
    assert_enqueued_jobs 2, only: UPDATE
    accesses(:writebook_jz).destroy!
    assert_enqueued_jobs 1, only: CLEANUP
    assert_equal 2, @card.pins.count
    assert_equal [ @remaining.id ], @card.pins.accessible.pluck(:id)

    release(2)
    assert_titles @remaining, "Print at noon", "Print at noon"
    assert_empty tray(@second)
    assert_enqueued_jobs 1, only: CLEANUP
    perform_enqueued_jobs only: CLEANUP
    assert_equal [ @remaining.id ], @card.pins.pluck(:id)
    assert_empty tray(@second)
  end

  test "jobs from two waiting edits render the last committed title" do
    rename "Print at noon"
    rename "Print at dusk"
    release(3)
    [ @remaining, @second ].each do |pin|
      assert_titles pin, "Print at dusk", "Print at dusk", "Print at dusk"
      assert_not_includes tray(pin).join, "Print at noon"
    end
  end

  test "a replacement already sent is separate from a job still waiting" do
    rename "Print at noon"
    release(2)
    assert_titles @second, "Print at noon", "Print at noon"
    rename "Print at dusk"
    accesses(:writebook_jz).destroy!
    perform_enqueued_jobs only: UPDATE
    assert_performed_jobs 3, only: UPDATE
    assert_titles @remaining, "Print at noon", "Print at noon", "Print at dusk"
    assert_titles @second, "Print at noon", "Print at noon"
    assert_not_includes tray(@second).join, "Print at dusk"
  end

  private
    def rename(title)
      put card_path(@card), params: { card: { title: title } }, as: :json
      assert_response :success
      assert_equal title, response.parsed_body.fetch("title")
    end

    def release(count)
      assert_enqueued_jobs count, only: UPDATE
      assert_empty tray(@remaining)
      assert_empty tray(@second)
      perform_enqueued_jobs only: UPDATE
      assert_performed_jobs count, only: UPDATE
    end

    # Check even payloads the HTML parser would skip.
    def tray(pin)
      broadcasts(stream_name_from([ pin.user, :pins_tray ]))
    end

    def assert_titles(pin, *expected)
      assert_equal expected.length, tray(pin).length
      messages = capture_turbo_stream_broadcasts([ pin.user, :pins_tray ])
      actual = messages.map do |stream|
        assert_equal "replace", stream["action"]
        assert_equal ActionView::RecordIdentifier.dom_id(pin), stream["target"]
        stream.css(".card__title").sole.text.strip
      end
      assert_equal expected, actual
    end
end
