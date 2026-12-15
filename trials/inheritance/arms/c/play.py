"""Play trials/pins/scenario.json against the app through its pages.

Usage: python3 play.py APP_DIR PORT OUT.json
Starts APP_DIR in production mode on a fresh SQLite file, makes the scenario's
people, boards and cards with bin/rails runner, then plays every step as each
person in their own cookie session over HTTP, and writes what each person saw
on My pins after each observed step.
"""
import html.parser, http.cookiejar, json, os, secrets, shutil, subprocess, sys, tempfile, time
import urllib.error, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SCENARIO = os.path.join(ROOT, "spec", "scenario.json")
PASSWORD = "scenario-pass-1"


class Page(html.parser.HTMLParser):
    """Collects links, forms (with inputs, selects and button text) and pin titles."""

    def __init__(self, text):
        super().__init__()
        self.links, self.forms, self.pin_titles, self.sections = [], [], [], []
        self._a = None
        self._form = None
        self._button = None
        self._select = None
        self._option = None
        self._section = None
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "section":
            self._section = a.get("id")
        if tag == "a":
            self._a = {"href": a.get("href"), "text": "", "class": a.get("class", ""), "section": self._section}
        if tag == "form":
            self._form = {"action": a.get("action"), "method": a.get("method", "get"), "fields": {},
                          "buttons": [], "selects": {}, "section": self._section}
        if self._form is not None:
            if tag == "input" and a.get("name") and a.get("type") != "submit":
                self._form["fields"][a["name"]] = a.get("value", "")
            if tag == "input" and a.get("type") == "submit":
                self._form["buttons"].append(a.get("value", ""))
            if tag == "button":
                self._button = ""
            if tag == "select":
                self._select = a.get("name")
                self._form["selects"][self._select] = {}
            if tag == "option" and self._select:
                self._option = {"value": a.get("value"), "text": ""}

    def handle_data(self, data):
        if self._a is not None:
            self._a["text"] += data
        if self._button is not None:
            self._button += data
        if self._option is not None:
            self._option["text"] += data

    def handle_endtag(self, tag):
        if tag == "a" and self._a is not None:
            self._a["text"] = self._a["text"].strip()
            self.links.append(self._a)
            if "pin-title" in self._a["class"].split():
                self.pin_titles.append(self._a["text"])
            self._a = None
        if tag == "button" and self._button is not None:
            self._form["buttons"].append(self._button.strip())
            self._button = None
        if tag == "option" and self._option is not None:
            self._form["selects"][self._select][self._option["text"].strip()] = self._option["value"]
            self._option = None
        if tag == "select":
            self._select = None
        if tag == "form" and self._form is not None:
            self.forms.append(self._form)
            self._form = None
        if tag == "section":
            self._section = None


class Person:
    def __init__(self, base, name, email):
        self.base, self.name, self.email = base, name, email
        self.jar = http.cookiejar.CookieJar()
        self.opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self.jar))

    def get(self, path):
        with self.opener.open(self.base + path, timeout=15) as r:
            return Page(r.read().decode("utf-8")), r.geturl()

    def submit(self, form, extra=None):
        data = dict(form["fields"])
        data.update(extra or {})
        body = urllib.parse.urlencode(data).encode()
        with self.opener.open(urllib.request.Request(self.base + form["action"], data=body), timeout=15) as r:
            return Page(r.read().decode("utf-8")), r.geturl()

    def sign_in(self):
        page, _ = self.get("/session/new")
        form = next(f for f in page.forms if f["action"] == "/session")
        page, url = self.submit(form, {"email_address": self.email, "password": PASSWORD})
        if url.endswith("/session/new"):
            raise SystemExit(f"sign in failed for {self.name}")

    def open_card(self, title):
        page, _ = self.get("/cards")
        links = [l for l in page.links if l["text"] == title and l["href"].startswith("/cards/")]
        if len(links) != 1:
            raise SystemExit(f"{self.name} cannot find card {title} on the cards page")
        return self.get(links[0]["href"])[0]

    def pin(self, title):
        page = self.open_card(title)
        form = next(f for f in page.forms if "Pin" in f["buttons"])
        self.submit(form)

    def move(self, title, board):
        page = self.open_card(title)
        form = next(f for f in page.forms if "Move" in f["buttons"])
        self.submit(form, {"board_id": form["selects"]["board_id"][board]})

    def revoke(self, member, board):
        page, _ = self.get("/cards")
        forms = [f for f in page.forms if f"Remove {member}" in f["buttons"]]
        # Match the board by the form's action, /boards/<id>/memberships/<id>.
        boards = board_ids(self)
        target = [f for f in forms if f["action"].startswith(f"/boards/{boards[board]}/")]
        if len(target) != 1:
            raise SystemExit(f"{self.name} cannot remove {member} from {board}")
        self.submit(target[0])

    def my_pins(self):
        page, _ = self.get("/pins")
        return page.pin_titles


def board_ids(person):
    """Board names to ids, read from the section ids and h2 text on the cards page."""
    with person.opener.open(person.base + "/cards", timeout=15) as r:
        text = r.read().decode("utf-8")
    result = {}

    class P(html.parser.HTMLParser):
        sid = None
        in_h2 = False
        def handle_starttag(self, tag, attrs):
            a = dict(attrs)
            if tag == "section":
                P.sid = a.get("id")
            if tag == "h2":
                P.in_h2 = True
        def handle_endtag(self, tag):
            if tag == "h2":
                P.in_h2 = False
        def handle_data(self, data):
            if P.in_h2 and P.sid and data.strip():
                result[data.strip()] = P.sid.split("_")[-1]
    P().feed(text)
    return result


def main():
    app_dir, port, out = os.path.abspath(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    scenario = json.load(open(SCENARIO, encoding="utf-8"))
    people = sorted({p for members in scenario["boards"].values() for p in members})
    emails = {p: f"{p.lower()}@example.test" for p in people}
    # Who manages: the scenario's move and revoke are done by Lee on both boards.
    managers = {a[1] for s in scenario["steps"] for a in s["actions"] if a[0] in ("move", "revoke")}

    work = tempfile.mkdtemp(prefix="play-", dir=HERE)
    env = dict(os.environ, RAILS_ENV="production", DATABASE_PATH=os.path.join(work, "app.sqlite3"),
               SECRET_KEY_BASE=secrets.token_hex(64), RAILS_ASSUME_SSL="false", RAILS_FORCE_SSL="false",
               RAILS_LOG_LEVEL="warn")
    run = lambda *cmd: subprocess.run(cmd, cwd=app_dir, env=env, check=True, capture_output=True, text=True)
    run("bin/rails", "db:prepare")
    setup = {"people": emails, "password": PASSWORD, "boards": scenario["boards"],
             "cards": scenario["cards"], "managers": sorted(managers)}
    seed = os.path.join(work, "setup.json")
    json.dump(setup, open(seed, "w"))
    run("bin/rails", "runner", """
      s = JSON.parse(File.read(ARGV[0]))
      s["people"].each { |name, email| User.create!(name: name, email_address: email, password: s["password"]) }
      s["boards"].each do |board_name, members|
        board = Board.create!(name: board_name)
        members.each do |name|
          board.memberships.create!(user: User.find_by!(name: name), manager: s["managers"].include?(name))
        end
      end
      s["cards"].each { |title, board_name| Board.find_by!(name: board_name).cards.create!(title: title) }
    """, seed)

    log = open(os.path.join(work, "server.log"), "w")
    server = subprocess.Popen(["bin/rails", "server", "-b", "127.0.0.1", "-p", str(port),
                               "-P", os.path.join(work, "server.pid")],
                              cwd=app_dir, env=env, stdout=log, stderr=subprocess.STDOUT)
    base = f"http://127.0.0.1:{port}"
    try:
        for _ in range(100):
            try:
                urllib.request.urlopen(base + "/up", timeout=2).read()
                break
            except (urllib.error.URLError, ConnectionError):
                time.sleep(0.2)
        else:
            raise SystemExit("server did not start")

        sessions = {p: Person(base, p, emails[p]) for p in people}
        for person in sessions.values():
            person.sign_in()

        record = {}
        for step in scenario["steps"]:
            for action in step["actions"]:
                verb, who, *rest = action
                getattr(sessions[who], verb)(*rest)
                print("did", json.dumps(action))
            if "observe" in step:
                record[step["observe"]] = {p: sessions[p].my_pins() for p in people}
                print("saw", step["observe"], json.dumps(record[step["observe"]]))
        json.dump(record, open(out, "w"), indent=2)
    finally:
        server.terminate()
        server.wait(timeout=20)
        log.close()
        shutil.rmtree(work)


if __name__ == "__main__":
    main()
