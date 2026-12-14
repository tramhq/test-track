# Run from a disposable, pinned Fizzy checkout. See README.md.
abort "Use the SQLite test environment" unless ENV["RAILS_ENV"] == "test" &&
  ENV["DATABASE_ADAPTER"] == "sqlite" &&
  ENV.values_at("DATABASE_URL", "PRIMARY_DATABASE_URL", "CABLE_DATABASE_URL").all?(&:nil?)
require "test_helper"

class TestTrackPinsTest < ActionDispatch::IntegrationTest
  INPUT = JSON.parse(File.read(File.join(__dir__, "scenario.json")))
  OUTPUT = Pathname.new(ENV.fetch("PINS_OUTPUT"))
  CARD_CLEANUP = Card::CleanInaccessibleDataJob
  BOARD_CLEANUP = Board::CleanInaccessibleDataJob

  setup do
    seed
    @browsers = @users.transform_values do |user|
      open_session { |browser| browser.sign_in_as(user) }
    end
    assert_equal @users.size, @browsers.values.map { |browser| browser.cookies[:session_token] }.uniq.size
    clear_enqueued_jobs
    assert snapshot.values.all?(&:empty?)
  end

  %w[late early].product(%w[late early]).each do |card, board|
    test "card cleanup #{card} and membership cleanup #{board}" do
      observations = {}
      INPUT.fetch("steps").each do |step|
        step.fetch("actions").each { |action| act(*action) }
        phase = step.fetch("observe")
        observations[phase] = snapshot(phase)
        if phase == "moved"
          assert_enqueued_jobs 1, only: CARD_CLEANUP
          perform_enqueued_jobs only: CARD_CLEANUP if card == "early"
        elsif phase == "revoked"
          assert_enqueued_jobs 1, only: BOARD_CLEANUP
          perform_enqueued_jobs only: BOARD_CLEANUP if board == "early"
        end
      end

      act("move", "Lee", "Signal", "Commons")
      perform_enqueued_jobs only: [ CARD_CLEANUP, BOARD_CLEANUP ]
      assert_performed_jobs 2, only: CARD_CLEANUP
      assert_performed_jobs 1, only: BOARD_CLEANUP
      @browsers.each_value do |browser|
        assert_equal "Commons", request_json(browser, :get, card_path(@cards.fetch("Signal"))).dig("board", "name")
      end
      returned = snapshot
      prefix = "card-#{card}-membership-#{board}"
      OUTPUT.join("#{prefix}.json").write(JSON.pretty_generate(observations) + "\n")
      OUTPUT.join("#{prefix}-returned.json").write(JSON.pretty_generate(returned) + "\n")
    end
  end

  private
    def seed
      account = Current.without_account do
        Account.create_with_owner(account: { name: "Pin workshop" }, owner: { name: "Lee", identity: identity("Lee") })
      end
      Current.account = account
      Current.user = account.users.owner.sole
      integration_session.default_url_options[:script_name] = account.slug
      @users = { "Lee" => Current.user }
      %w[Mira Jules].each do |name|
        @users[name] = account.users.create!(name: name, identity: identity(name), role: :member, verified_at: Time.current)
      end
      @boards = INPUT.fetch("boards").to_h do |name, members|
        board = account.boards.create!(name: name, all_access: false)
        board.accesses.grant_to(@users.fetch_values(*members))
        [ name, board ]
      end
      @cards = INPUT.fetch("cards").to_h do |title, board|
        [ title, @boards.fetch(board).cards.create!(title: title, status: :published) ]
      end
    end

    def identity(name)
      Identity.create!(email_address: "#{name.downcase}@pin-workshop.example")
    end

    def request_json(browser, method, path, params = nil)
      browser.public_send(method, path, params: params, as: :json)
      browser.assert_response :ok
      browser.response.parsed_body
    end

    def act(action, actor, item, destination = nil)
      browser = @browsers.fetch(actor)
      case action
      when "pin"
        browser.post card_pin_path(@cards.fetch(item)), as: :json
        browser.assert_response :no_content
      when "move"
        result = request_json(browser, :put, card_board_path(@cards.fetch(item)),
          board_id: @boards.fetch(destination).id)
        assert_equal item, result.fetch("title")
        assert_equal destination, result.fetch("board").fetch("name")
      when "revoke"
        board = @boards.fetch(destination)
        members = INPUT.fetch("boards").fetch(destination) - [ item ]
        ids = @users.fetch_values(*members).map(&:id)
        result = request_json(browser, :put, board_path(board),
          board: { all_access: false }, user_ids: ids)
        assert_equal board.id, result.fetch("id")
        assert_equal ids.sort, result.fetch("user_ids").sort
      else
        flunk "Unknown action #{action}"
      end
    end

    def snapshot(phase = nil)
      @browsers.to_h do |name, browser|
        cards = request_json(browser, :get, my_pins_path)
        json = browser.response.body
        assert_kind_of Array, cards
        titles = cards.map { |card| card.fetch("title") }
        browser.get my_pins_path
        browser.assert_response :ok
        html = browser.response.body
        frame = browser.response.parsed_body.at_css(".pins-list turbo-frame#pins")
        assert_equal titles, frame.css(".card__title").map { |heading| heading.text.strip }
        if (phase == "moved" && name == "Mira") || (phase == "revoked" && name != "Lee")
          signal = @cards.fetch("Signal")
          [ "Signal", "Studio", signal.id, @boards.fetch("Studio").id, card_path(signal) ].each do |detail|
            assert_not_includes json, detail
            assert_not_includes html, detail
          end
          browser.get card_path(signal), as: :json
          browser.assert_response :not_found
        end
        [ name, titles ]
      end
    end
end
