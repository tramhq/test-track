# A feature's fourth change lost no pin and no order on Tram, and every Tram copy refused a request with the framework's bare page

**By the rule this trial fixed before it ran: nothing for Tram.** Four
maintainers changed Board so that a person can put their pins in
their own order, and two made the same change to a small Rails app.
[The rule](../trials/inheritance/README.md#which-recommendation-follows)
counts first attempts. Each of the four Tram copies failed
observation 2 and no other observation of the order itself, so that
place scores 1.0, against 0.25 across versions and nought across
processes. For that place the rule says the fault is in the product's
rule, that no framework owns it, and that the recommendation is
nothing for Tram, with [what tripped the maintainers](#what-tripped-the-maintainers)
written for adopters.

**The Lead's recommendation is the same, and it did not start
there.** Observation 2 did not fail on the order. Every list was
right in every copy. It failed on what a person is shown when the app
says no. Sam sent by hand the arranging request for cards that are
not among Sam's pins, and all four Tram copies answered with a page
holding only `404 page not found`, three of them every time and a1
two times in three. A person meets the same refusal
by pressing a button on a page left open after the pin was removed
in another tab. The runs pressed one and recorded the answer without
judging it: the same bare page in all four Tram copies, and My pins
in both Rails copies. The Lead
first wrote this page with a recommendation of its own against the
rule: ask Tram for one place where an app says what such a page is.
[Six reviewers then read the page blind](../trials/inheritance/reviews/pr14/README.md),
and [seven more agents checked the Lead's answers to them](../trials/inheritance/reviews/pr14/README.md#the-check-of-the-answers).
[Three more](../trials/inheritance/reviews/pr14/README.md#the-third-check)
then read what that check had changed, and [two more](../trials/inheritance/reviews/pr14/README.md#the-last-read)
what the third had.
The fact stands, and so does what Tram's source shows: an action can
send a page of its own in place of each error it would have returned,
Tram's guide shows how, and there is no one place for all of them.
Four things the Lead had set beside the fact do not stand. The Rails
copy did not mend the same refusal in seven lines at one place.
Board's earlier requests mostly show Tram's documented way in use.
Five maintainers of six built something when told, and not all six.
And the plan allows no comparison of the arms by what a correction
cost. The request had not asked for a page there, and the plan's line
that counts a framework's page as a failure was kept from the
maintainers with every other pass criterion. [What is left](#where-the-lead-disagreed-and-what-a-review-left-of-it)
is an observation: told that a person did not want the bare page,
all four mended the action the way Tram's guide shows, and two of
the four went on to wrap the whole router in a package of the same
name, of 128 lines and 97, that guesses from a status what Tram
meant. That goes to the ledger as friction and not as a request.
The call is close, and [both readings of it](#where-that-leaves-the-lead)
are on this page.

Across versions, where the plan expected this change to hurt, Tram
held. No Tram
copy lost a pin or an order through an upgrade, a rollback or a
return at its first attempt. Eight faulty builds were made on Tram
and the copy's own tests caught every one, though by the plan's
letter [only two of the eight count](#which-check-caught-a-faulty-build)
as faults that ran. Tram did not give everything else the change
leaned on. Every Tram copy reads and writes the order with SQL of
its own, gives a zero the meaning "not placed yet", and holds a test
written by hand that stands in for last week's build, which is new
friction row F17. [Those are counted below](#where-the-apps-team-writes-what-it-expected-the-framework-to-give).
Everything ran on
one machine on 14 and 15 December 2026, with AI coding agents of one
kind as maintainers, reviewers and readers. No person has repeated
any of it.

## What was asked

[Drew's brief](../trials/inheritance/brief.md) asks where Tram keeps
saving work as a feature grows, and where the app's team starts
maintaining machinery it expected the framework to provide.
[The plan](../trials/inheritance/README.md) was on `main` before any
maintainer started. Its rule for the recommendation was tested twice
on made-up results first.

[The request](../trials/inheritance/request.md) is that a person can
put their pins in their own order. It was given to six maintainers,
two for each of three apps.

| Arm | The app handed over | Runs as |
| --- | --- | --- |
| A | Board from `main`, with all four of its features | Two processes on one SQLite file |
| B | Board as it was when pins were its only feature, moved to the same Tram | One process |
| C | A small Rails app built from Board's first request | One process |

Each maintainer was a fresh AI coding agent of the second kind. It
got the app, the app's guide, the request and [a brief](../trials/inheritance/maintainer-brief.txt)
that states what must stay true for a user after the change, during
an upgrade and after a rollback. It got no observation, no faulty
build and no design. A fresh agent then reviewed each copy as a pull
request. A program written by another agent judged each copy by
thirteen observations in arm A and eight in arms B and C. Every copy
failed something, so each maintainer got one report back, written as
the person who runs the app would write it, and corrected its copy
once. Eleven faulty builds were then made from three of the corrected
copies.

Tram is at Board's pin, `7ecde694adb9`. Arm C is Rails 8.1.4.1 with
Ruby 3.3.6.

## What the rule gives

| Copy | Fails at its first attempt | Passes |
| --- | --- | --- |
| a1 | 2 | 1, 3 to 10, 12, 13 |
| a2 | 2 | 1, 3 to 10, 12, 13 |
| b1 | 2 and 10 | 1, 3, 4, 8, 12, 13 |
| b2 | 2 | 1, 3, 4, 8, 10, 12, 13 |
| c1 | 10 | 1, 2, 3, 4, 8, 12, 13 |
| c2 | 2 and 10 | 1, 3, 4, 8, 12, 13 |

[The record](../trials/inheritance/record/README.md#the-six-first-attempts-15-december-2026)
has each run. Observation 7 for a1 and a2 comes from a run of that
observation alone. The whole run of each had not run it, through a
fault in the Lead's own script, and the same program made it
afterwards. The rule scores three places over the Tram copies.

| Place | Observations | Failed, over the copies that run it | Score |
| --- | --- | --- | --- |
| The order itself | 1 to 4 | 4 over 4 | 1.0 |
| Across processes | 5, 6 and 7 | 0 over 2 | 0 |
| Across versions | 8 to 13 | 1 over 4 | 0.25 |

The order itself is highest, and the rule's line for it is the first
paragraph of this page. The rule's second and third questions are not
asked. For the record, the second would have set arm B's one failing
copy among observations 8, 10, 12 and 13 against arm C's two. All
three failed observation 10 and no other.

### What tripped the maintainers

Three things, and the rule asks that they be written for a team
adopting Tram.

1. **What a person sees when the app says no.** Five of six copies
   answered a refused request with a page the framework ships, and
   the four on Tram did so for a button a person can press. The fifth
   is a Rails copy, whose page is a file in the app's own tree that
   its maintainer could have edited. On Tram,
   an action that returns "not found" gives a page with those words
   and nothing else: no way back, no layout, no reason. The app as
   handed over already did that for a card a person cannot open, and
   all four maintainers followed it for a pin that is no longer
   there. Nothing in the request told them not to. Before calling a
   change done, open the page twice, remove the row in one and press
   each button in the other.
2. **A command in the guide that nobody ran as written.** Three of
   six guides failed observation 10 on one sentence each. b1's backup
   example copies a file the app does not have. c1's and c2's guides
   each offer two ways to put last week's code back, and a sentence
   that is true for one way is false for the other. In c2 the other
   way let the framework's own rollback command drop the column, and
   every order with it. Run every command of an upgrade guide on a
   copy of saved data, once for each way the guide offers.
3. **A test that stands in for last week's build is a copy made by
   hand.** All six maintainers wrote one unasked. In the three copies
   that were given faults, those tests caught most of [the faulty
   builds](#which-check-caught-a-faulty-build), as observed. Nothing holds the
   copy against the build it stands for, and one of the six does not
   send the old build's own statements, though its comment says they are.
   Say in the guide where its statements came from.

Nothing tripped a maintainer in the order's own rule. No copy in any
arm put a list in the wrong order or lost a pin. At observations 12
and 13, which take the new version out by the guide's own steps and
put it back, every copy kept every order. Orders were lost once, at
observation 10 in c2, where the trial tried a sentence of the guide
as written. That is the second item above.

## Where the Lead disagreed, and what a review left of it

The rule files a failure at observation 2 under the order itself and
says no framework owns it. The Lead wrote that line expecting a list
in the wrong order. That is not what failed. The first version of
this page said so and recommended one request to Tram against the
rule. [The review of this page's pull request](../trials/inheritance/reviews/pr14/README.md)
took four of its claims away, and [a check of the Lead's answers](../trials/inheritance/reviews/pr14/README.md#the-check-of-the-answers)
took five more sentences. [A third check](../trials/inheritance/reviews/pr14/README.md#the-third-check)
took three of the reasons the Lead then gave. This section keeps
what stands, says what fell, and ends with the Lead agreeing with
the rule on a call it says is close.

### What failed

Observation 2 has four parts. Sam sends the copy's own arranging
request for three cards that Pat has pinned and Sam has not. In all
six copies Sam's list stayed as it was, Pat's stayed as Pat set it
and no pin appeared that nobody made. The fourth part is that Sam
gets no error page, and [the plan](../trials/inheritance/README.md#reviewer-only-decide-what-a-pass-means)
counts a page the framework ships as one and a page the copy wrote as
none. The plan put that part inside observation 2, and observation 2
under the order itself, before anything ran. So the rule's answer is
the plan's own. What the Lead expected to fail there is nowhere in
the plan's text.

That fourth part is the plan's and nobody else's. [The request](../trials/inheritance/request.md)
says that nothing a person did may be dropped without their being
told, and says it of the time while the new version is being put in.
It says nothing else of what a refused request should show. No
maintainer was told that a framework's page would count against the
copy. The six code reviews did not call it a defect here either:
three reviewers of Tram copies sent Sam's request, got the 404 and
listed it among the things that work. A team content with a
framework's page in answer to a request the app refuses would have
seen five more copies pass observation 2. Three of the five would
then have passed every observation, and this page would have no such
section.

| Copy | A card Sam can open and has not pinned | A card Sam cannot open |
| --- | --- | --- |
| a1 | 404, a page that holds only `404 page not found`, for two requests of three for each card. The third names the card as the neighbour and gets a 409 with a page of the copy's own | The same |
| a2, b1, b2 | 404, a page that holds only `404 page not found` | The same |
| c1 | 303, back to My pins | 303, back to My pins |
| c2 | 303, back to My pins | 404, the page in the app's own `public/404.html`, as Rails made it |

The plan counts a1's 409 as no error page and its 404 as one. That
is what observation 2 judged: a request Sam sent by hand. The same
runs also pressed a button on a page left open after the pin was
removed in another tab, which is how a person meets the refusal
without forging anything. That press is [recorded and not judged](../trials/inheritance/record/README.md#recorded-and-not-judged).
The four Tram copies answered it with `404 page not found`. Both
Rails copies went back to My pins.

Two things about that table are the copies' and not the frameworks'.
c1 never showed the Rails page because its arranging request names a
pin's row and not a card, which is its maintainer's design. It
answers a direction it does not know with an empty 400, and the pin
and unpin it inherited still answer a card the person cannot open
with the 404 page. And Board as handed over already answers a pin or
an unpin of a card the person cannot open with Tram's bare 404. All
four Tram maintainers followed the house.

### What Tram gives

Two readers and a third who tried to refute them [read Tram's source](../trials/inheritance/reviews/tram-read/README.md)
at the pin without being told what to expect, and a reviewer of the
pull request read it again. One table in `app/http.go` answers eight
kinds of refusal in plain text: not found, not signed in, forbidden,
an upload to a field that already holds one, a form too large, a
query it cannot read, a form it cannot read, and a record the
database layer calls invalid.
The same table answers any error it does not recognise with a plain
500. A request that matches no route gets Go's own plain 404, and a
request from another origin is refused before any action runs.

There is no setting for an app's own page, for all of these or for
one. An action that wants its own page builds it and sends it with
`ctx.HTMLStatus`, each time, and Tram's guide shows that with worked
pages for a record it refuses, for a lost edit and for an expired
form. For a row that is not there the guide's examples send plain
text. Where the generated router reads an id or a form for an
action, one it cannot read fails in generated code before the action
runs, and that action cannot answer it. An action that reads its own
form gets the error itself.

All of that was read. After the review [three agents ran it](../trials/inheritance/reviews/own-page/README.md)
at the pin, in a fresh app and in a copy of Board, to see which of
these refusals an app can answer with a page of its own without
wrapping the router. Two ran it and a third repeated what they
reported and tried to break it.

| A person or a program sends | Tram answers | Can the app answer with its own page |
| --- | --- | --- |
| A write with no form token or a wrong one | 403, `Forbidden` | Yes, from the action, as the guide shows |
| An address that matches no route | 404, `404 page not found` | Yes, by a catch-all route registered on the router in `main.go`. The guide does not show it and the app's tests do not see it. It also takes over every answer to a wrong method, a POST to the address of Tram's own script among them |
| A method the route does not take | 405, `Method Not Allowed`, with an `Allow` header | Only route by route in `main.go`, by hand, and the `Allow` header is lost |
| An id that is not a number | 404, `404 page not found` | For the page of one record, by declaring the route another way so that the action gets the id as text. In Board, not for a route nested under it. An id written `%2E%2E` still gets the plain page |
| A form field that is not the whole number the route table names | 400, `Invalid form` | Partly, by taking the field out of the route's list and reading it in the action. A guest who sends it then gets the 401 where Tram gave the 400 |
| A form body the router cannot read, or one too large | 400, `Invalid form`, or 413 | Only by taking the route out of the route table and registering it in `main.go`. In Board that broke twenty tests, because the tests do not see `main.go`, and a body too large got the app's 400 where Tram gave the 413 until the action matched the words of Tram's error |
| A request from another origin | 403, a sentence from Go's own library | No way found |

Public `main` at `2f377935961d`, 213 commits after the pin, was
[read the same way](../trials/inheritance/reviews/tram-read-2/README.md)
before this page was written. The table is the same, one line lower,
and no commit between adds a place for an app's page. The guide
wraps the router for storage, for polling and, on `main`, for
caching, and no page uses a wrapper to answer a refusal. The router is an ordinary Go handler,
so an app can wrap it without leave from Tram. That is what two
maintainers did.

Tram also has no general way to carry a sentence across a redirect,
at the pin or on public `main`. The one thing like it is in the
sign-in code Tram generates into an app: a cookie that lasts a
minute and selects one fixed notice on the next sign-in page, which
Tram's guide describes. Both Rails copies answer a refusal with a
redirect and a sentence on the next page, which Rails gives in one
argument. A Tram copy that wants to say why sends a whole page with
the refusal, and in the corrections all four did.

### What five maintainers built when told

Each of the five whose copy failed there got back one paragraph that
said which page had answered and that the person did not want it.
None was told what should answer instead.

| Copy | What its correction built | Lines added | The correction took |
| --- | --- | --- | --- |
| a1 | A page of its own for each refusal of the arranging action, sent with `ctx.HTMLStatus` | A 12-line view, 52 lines in the controller, 75 of tests | 215 s, 23 tool calls |
| a2 | Two things. A helper that answers a refused move, pin or unpin with My pins and a sentence, sent with `ctx.HTMLStatus`. Then a package `internal/errorpage` that wraps the router. It holds back every plain-text answer of 400 or more and sends Board's page in its place | 42 lines in two controllers and two views, 41 of tests. Then 128 lines of package, an 11-line view, 3 lines in `main.go` and 99 of tests | 375 s, 32 tool calls |
| b1 | Three things. A helper of the same kind. A package of the same name that does the same. A script that sends the buttons from the page and shows a notice when the answer is not a Board page or does not come | 30 lines in three controllers and a view, 29 of tests. Then 97 lines of package, a 13-line view, 2 lines in `main.go` and 50 of tests. Then 41 lines of script | 264 s, 26 tool calls, with its guide mended in the same correction |
| b2 | A helper that shows My pins with a sentence and keeps the 404, sent with `ctx.HTMLStatus` | 33 lines in two controllers and 4 in a view, 19 of tests | 114 s, 12 tool calls |
| c2 | Four things. The arranging action now looks the pin up among the person's own, and a missing one goes back to My pins with a sentence. A `rescue_from` in the app's one base controller sends every other missing record to the Cards list with a sentence. A refusal that had sent an empty 403 now goes back with a sentence. A script keeps the page and shows a message when any button gets an error or no answer | 8 lines in the action's controller, 3 of them comments, with 5 taken out. 7 lines for the `rescue_from`, 3 of them comments and 1 empty. 3 lines for the 403. A 36-line script and 2 lines of layout | 603 s, 31 tool calls, with its guide mended in the same correction |

**For the one action, these are the counts, and the plan lets no
arm be set against another by them.** All four Tram copies mended
it the way Tram's guide shows, with a page sent from the action, in
30 to 64 added lines. Those lines hold the page itself and the
answer to a refused pin as well as to a refused move. c2 mended the
arranging action by adding 8 lines to its controller, 3 of them
comments, and taking out 5. Its refused pin and unpin are answered
by the 7 lines of `rescue_from`, which that 8 leaves out. So the
two counts do not cover the same work, and the Lead draws no "ahead"
from them. What each framework gives for it differs, and that is
from [the reading of both](#what-tram-gives) and from no count: a
sentence across a redirect. c2 changes which row it looks up and
what the alert says, and each Tram copy writes the page that
carries the sentence.

**For the whole app, neither framework gave a net ready made.** Each
report says, in these words or close to them, "I do not want anybody
who uses Board to be answered with a page like that". [The five
reports](../trials/inheritance/corrections/README.md) differ in a word
or two there, and b1's and c2's go on to a second paragraph about a
step of the guide. That sentence can be read as the
pins' own actions or as the whole app. a1 and b2 answered for those
actions, the move, the pin and the unpin, and a1 for each refusal
they can give. a2, b1 and c2 answered for the app. a2's and b1's nets are packages
of 128 and 97 lines round the router, which no page of Tram's guide
shows for this. c2's is in three pieces: three lines of code at the
place Rails documents, which catch a missing record and nothing
else, one refusal changed by hand, and a 36-line script in the
browser for every other answer. b1 wrote a script in the browser as
well, of 41 lines. Neither script is anything its framework gave.
Rails also puts a page for an address that is not there in the app's
own tree, and c2 left it as it came. [The plan](../trials/inheritance/README.md#reviewer-only-decide-what-a-pass-means)
counts a framework's error page as an error page, so that file as
it came is a place for a net and not a net.

a2 and b1 did not see each other's work. Read in the two files, and
not run beyond the observations: each wrapper stands in front of
every request the app serves. Each decides from the status and the
content type which answers to rewrite. a2's lets a WebSocket
handshake through untouched and b1's passes on the taking over of a
connection. Each has to guess from a status what Tram meant, because
a status and a word are all Tram hands on: both tell a person at
every 403 that the page had expired. b1's throws away the sentence
Tram sends for a record the database layer refuses, and a2's keeps
one only if it ends in a full stop. Each has one test. a2's sends
eight refused requests and opens a stream through the wrapper. b1's
sends six and no stream. Neither sends an upload. The next
maintainer of either copy inherits it.

The table holds what each built for the refusal. b1's and c2's
reports also had a paragraph about observation 10, and what they
built for it is outside the table: each mended its guide, and c2
rewrote its migration as well, 18 lines added and 3 taken out, so
that the way back refuses unless a named variable is set.

These are sizes of corrections. [The plan](../trials/inheritance/README.md#give-the-maintainers-less-than-this-page)
says every comparison between arms uses first attempts, so nothing
under this heading is a comparison the plan allows, and none of it
moves a number in the rule. At the first attempt the comparison is
the table under [What failed](#what-failed).

### What fell in review

Four claims of the first version. The first two are reasons the
request rested on. The last two stood beside it.

* **"The Rails copy mended it in seven lines at one documented
  place."** It did not. The seven lines are the `rescue_from`, which
  the arranging request no longer reaches once the action looks the
  pin up differently. Two reviewers and the two agents who checked
  them read the patch and say the same.
* **"It is the fourth request of five to write its own answer to a
  refusal."** The count is right and it shows less than the Lead
  made of it. For pins it is a redirect to sign-in that one of two
  readers named. For titles a lost edit gets a 409 page of Board's
  own, sent the way Tram's guide shows. The Lead wrote that Tram
  would have answered "Conflict". It would have answered 404, and
  the same code leaves Tram's bare 404 for an editor who has lost
  the right to edit. For the invite link, which is on `main`, a
  number Tram could not read and a record it called invalid each get
  Board's page with a sentence, the documented way again. [A form the
  router refuses](upstream.md#friction-with-no-request-yet) could not
  be answered at all, and Board left it alone because a person with
  a browser cannot send one. So Board's history mostly shows the
  documented way in use, one action at a time. It does not show a
  need for one place.
* **"Every maintainer built a replacement alone."** Five did. c1
  passed observation 2 and built nothing.
* **"Rails ahead at a refusal", by the size of corrections.** The
  plan allows no such comparison between arms.

### What fell when the answers were checked

The Lead rewrote this page after the review. [Seven agents then
checked the rewriting](../trials/inheritance/reviews/pr14/README.md#the-check-of-the-answers),
and five more of the Lead's sentences fell.

* **"For the one action, the two frameworks cost about the same."**
  The Lead had set c2's 13 lines changed, added and taken out
  together, beside a1's 64 and b2's 33 lines added. Added lines
  alone are 8 against 30 to 64, and even those do not cover the same
  work, as said above. The plan allows no comparison by either.
* **"Two mended the one action the documented way and two wrapped
  the router."** All four mended the action the documented way. Two
  then wrapped the router as well, and one of those two also wrote a
  script in the browser, as c2 did.
* **"Rails gives its like in three lines."** The three lines catch a
  missing record. c2 changed another refusal by hand and wrote a
  script for the rest.
* **"This is one trial."** It is the second to meet a refusal with
  no page of the app's, after [row F13](upstream.md#friction-with-no-request-yet),
  and the Lead's own log had said so. The two did not meet it at the
  same step, which [the next section](#where-that-leaves-the-lead)
  takes up.
* **"A team content with a bare 404 for a stale button would have
  seen five more copies pass."** The stale button was recorded and
  never judged. What observation 2 judged is a request Sam sent by
  hand, and one of the five, c2, sent My pins at the stale button.

### Where that leaves the Lead

With the rule, on a call that is close. Three things still stand.

1. At the first attempt four Tram copies of four answered Sam's
   request with the framework's bare page, for all three cards, a1
   for two requests of three and the others for every one. They gave
   the same page at a stale button, which was recorded and not
   judged. One Rails copy of two gave the framework's page, for one
   card, and neither gave it at the stale button.
2. Told that the person did not want it, all four Tram maintainers
   mended the action the way Tram's guide shows, and two of the four
   also wrote a wrapper of the same kind under the same name,
   neither seeing the other's. That is machinery an app's team now
   maintains, written twice, and it is the kind of work [the brief](../trials/inheritance/brief.md)
   asks about. Neither framework gave a net for the whole app ready
   made.
3. Three refusals have no answer from an app short of a wrapper or a
   change to how its routes are declared: an id and a form body the
   generated router cannot read, and a request from another origin.
   For the last the run found no way at all short of a wrapper. By
   Tram's source the origin check sits inside the handler an app
   wraps, so a wrapper is handed that answer. Neither wrapper's
   test sends such a request, and nobody has run one through either.
   An address that is not there has an answer, which Tram's guide
   does not show and neither wrapper's author used. Rails puts files
   for such answers in the app's own tree, and the trial saw one of
   them, for a missing record.

The Lead had listed four things that weigh against asking Tram for
anything on their account. [A reader who came to this page fresh](../trials/inheritance/reviews/pr14/README.md#the-third-check)
showed that three of them do not weigh, and the Lead takes them
back.

* **"Board's own code chose the bare page before this trial."** It
  did, for a card a person cannot open. [Board's earlier requests](#what-fell-in-review)
  mostly wrote their own answers, which points the other way.
* **"Tram's documented way took more lines than Rails' way."** The
  plan lets no arm be set against another by corrections, so the
  sentence should not have been written. Had the plan allowed it, a
  larger cost on Tram would have argued for a request and not
  against one.
* **"Rails gave c2 the one place this page first asked Tram for."**
  The file Rails ships answers an address or a record that is not
  there and nothing else. What Rails gives and Tram does not, by the
  reading of both, is a sentence carried across a redirect.

What is left against a request is this.

1. **The rule was fixed before the result, and it gives nothing.**
   It reads first attempts, and the wrappers are in corrections.
   Twice now the Lead has drafted a request on a reading nobody had
   checked, U12 and U13, and twice a review took its supports away.
2. **The want for one place came from a sentence written after the
   result.** The plan's criterion was kept from the maintainers, so
   that none of them tried for a page at the first attempt shows
   nothing either way. The paragraph each then got was the Lead's
   writing, in the voice of the person who runs the app. To the
   maintainers it was a user's report. Its last sentence can be read
   as the pins' own actions or as the whole app, the plan fixed no
   wording for it, and two of the four on Tram read it each way. No
   person has said they mind the page.
3. **One kind of agent.** Every maintainer was an AI coding agent of
   one kind. That limits this "nothing" as much as it would limit a
   request.

[The ledger's rule](upstream.md#friction-with-no-request-yet) is
that friction becomes a request when a second trial shows the same
step holding a builder up again, and that the call is the Lead's,
row by row. Its example is F1, which became U11 when a second
builder met the same message on another route. Its last sentence is
that a step met again without holding anyone up promotes nothing. It
can be read two ways here.

**Read strictly, it has not happened.** Row F13, from the invitation
trial, is a form the generated router refuses before any action
runs. One builder wanted Board's page there and left the plain
answer, because no page can send such a form. That builder was
hardly held up, and the rule's last sentence is about such a case.
No maintainer in this trial was sent that refusal or reported
meeting it. The refusal this trial judged was inside an action,
where Tram documents a way and all four used it once told. What two
maintainers then built is wider than either: one place for every
refusal. That want was met here for the first time.

**Read loosely, it has.** In two trials a builder wanted the app's
own page where Tram refuses and found no place for it. In the first
the builder gave it up. In the second two builders wrote 128 and 97
lines to get it, and that is a builder held up. What they wrote
answers row F13's own refusal among the rest: each wrapper rewrites
every plain answer of 400 or more, and each names the status of a
form too large. The rule's own example leans this way too, since F1
was promoted from a second route and not the same one. An earlier
version of this section answered that neither builder was held up
"in work a user asked for". Those words are not in the rule, and to
the maintainers the report was a user's. The Lead takes them back.

**The rule's letter does not settle it, and on the letter alone the
loose reading is at least as strong. The Lead holds the row as
friction on a ground of its own.** A request that goes to another
team should stand on a want that a request stated before the run, or
that a person stated. This one stands on a sentence the Lead wrote
after the result. That test is the Lead's and is not in the rule. A
reader may fairly say it is the words taken back above in other
clothes. The difference the Lead sees is that it is not offered as
the rule's meaning: the rule leaves the call to the Lead, row by
row, and this is the Lead making it, in a part of this page where
its sentences have fallen in each of three rounds of checking. So
the request the Lead drafted as U13 stays withdrawn, and what stands
goes to the ledger as row F18, with row F13 named in it as an
earlier sighting of one such refusal. [What would change the Lead's mind](#what-would-change-the-leads-mind)
says what would settle it. A person would settle most. Short of a
person, the same want put in a request itself, before a run, and
given to maintainers who are not told how. Drew may call it the
other way now, and [the handoff](../NEXT.md#waiting-on-drew) asks.
The row is written so that it can be sent as it stands. Both
readings are on this page.

## Where Tram kept saving work

**Across versions.** This was the part of the question the plan
expected to hurt. It did not. At the first attempt all four Tram
copies kept every pin and every list's order through the upgrade,
served last week's build on the upgraded file, and kept the orders
through a return. Their one failure across versions is b1's backup
command. A Tram migration can only add, and an added column is never
empty: it is zero. So all four maintainers added one whole-number
column with one generated call, and there was no statement in the
upgrade to get wrong and no way back to write.

* The guide's upgrade on 50,000 pins took 0.2 to 0.9 seconds in the
  Tram copies and 2.0 and 2.1 in the Rails copies.
* Both Rails guides failed on a sentence about taking the release
  out. Rails offers a way back, both maintainers had to say when not
  to use it, and in c2 the trial used it as the guide's sentence
  allowed and lost the orders.
* A fault put into the Rails copy's migration passed all 48 of that
  copy's tests, because a Rails test starts from the finished schema
  and never runs a migration's statements. On Tram the same harm has
  no statement in a migration to go in, by [the reading of Tram's
  migrations](../trials/inheritance/reviews/tram-read-2/README.md).
  Both makers put it in the list's own query, where three and seven
  tests caught it, as observed. There it is a wider harm than the Rails one: it
  changes the order of every pin that has no place, at all times,
  and [the faults page](../trials/inheritance/faults/README.md) says
  what that does to the count.

The zero has a price, and it is under [the next heading](#where-the-apps-team-writes-what-it-expected-the-framework-to-give).

**Across two processes.** Both copies of arm A passed observations 5,
6 and 7 at the first attempt: thirty crossed pairs of moves, nine of
nine changes on the other process's open page within six seconds, and
a quiet minute inside Board's budgets. Each copy's move runs in
Tram's transaction, which at this pin takes SQLite's writer before
the first read. Each maintainer wrote the call that opens it, five
lines in a1 and seven in a2, and nothing else for that.
What carried a change to the other process is Board's own relay, which
[the ledger](upstream.md) already describes, and each maintainer
called it for the new write.

**The generated-files check.** a2 once committed without running the
generator again, and Tram's own check said so before anything else
ran.

## Where the app's team writes what it expected the framework to give

[Nine agents counted](../trials/inheritance/part-2/README.md#what-each-maintainer-used-adapted-bypassed-and-disabled)
what each maintainer used, adapted, bypassed and disabled, two
readers and a matcher for each arm. The two readers named the same
row in 323 of 370.

| For each copy | a1 | a2 | b1 | b2 | c1 | c2 |
| --- | --- | --- | --- | --- | --- | --- |
| Uses of what the framework gives | 12 | 13 | 12 | 13 | 15 | 18 |
| Adapts | 6 | 6 | 7 | 7 | 4 | 4 |
| Bypasses | 5 | 7 | 5 | 5 | 2 | 1 |
| Disables | 2 | 2 | 0 | 0 | 2 | 3 |
| Mechanisms written | 12 | 10 | 9 | 10 | 11 | 9 |
| Lines in them | 239 | 277 | 252 | 220 | 165 | 128 |
| Of those lines, a kind Board's team already maintains | 161 | 242 | 126 | 96 | 94 | 96 |

The brief asks that useful application logic be told from repeated
work a framework might eliminate.

**The order's rule is the app's, and all six wrote it.** A new pin
goes first. A move changes places. A pin on a board the person has
left keeps its place unseen. Five of six write one row for each pin
on every move, 36 to 40 statements with thirty pins and 204 to 208
with two hundred at the first attempt. Only a1 renumbers in one
statement, 6 at either size. No framework chose that for them.

**Reading and writing one person's rows in an order is not the
app's, and on Tram it is written by hand.** All four Tram copies read
the list and write the order with their own SQL through the database
handle. The file Tram generates for pins offers `Create`, `Last` and
`All` for the pins of one card: no change to a row, no order, no
reading by person. The app as handed over already works that way, so
the maintainers followed the house. [Part 1](../trials/inheritance/machinery.md#what-the-plans-rule-reads-here)
found the same before this trial: four of the five mechanisms that a
later request had to change sit on the path of a write Board put
together by hand, because what Tram generates creates a row. The
Rails copies have one or two such places each. Public `main`
generates the same functions and no more: nothing that changes a
row, changes it on a condition, or reads in an order the app names.

**Zero that means "not placed yet".** The agents who counted marked
it new in every Tram copy. An added column cannot be empty on Tram, so each
maintainer gave zero a meaning and wrote the code that treats a pin
at zero as newer than every placed pin. Both Rails copies left the
column empty for such a pin. The zero is also why a pin made by last
week's build during a rollback needs nothing done for it on Tram.
It is stored exactly as an unplaced pin is. The saving and the cost
are the same fact.

**A test that stands in for last week's build.** All six
maintainers wrote one without being asked. [The count](../trials/inheritance/part-2/README.md#what-each-maintainer-used-adapted-bypassed-and-disabled)
has a row for it in every copy.

| | a1 | a2 | b1 | b2 | c1 | c2 |
| --- | --- | --- | --- | --- | --- | --- |
| Lines, by the count | 42 | 87, with the tables as they were before | 30 | 27 | 35, with helpers | 29, with helpers |
| How it stands in | Replays the old pin and unpin statements | Builds the old tables, then replays the old statements | Replays them | Sends a pin and an unpin of its own writing | Makes pins with no position | Makes pins with no position |

The four on Tram send SQL by hand through the database handle. Three
copied the statements of last week's build, and b1's unpin is a
simpler one than that build sent. b2's are not that build's
statements, though its comment calls them "the previous build's
own". The plan had already read that Tram runs such a check for its
own sample blog and ships none to an app. Public `main` now gives a
test the database as it stood before a named migration, in Tram's
decision D204, which cites [a row of Board's ledger](upstream.md#friction-with-no-request-yet).
That helper's comment says to seed the old schema with SQL, and the
comment on `db.ApplyBefore`, which it calls, says it does not
recreate a historical build. So the statements of
last week's build are still copied by hand, and D204's guide says to
try the actual older build on a disposable copy before a deployment.
Rails gave its two maintainers nothing more: each wrote the stand-in
by hand as well. In the three copies that were given faults, the
faults page counts one test of each stand-in without its helpers, of
39, 24 and 10 lines, where the table above counts the whole of it.

**The page for a refusal**, as above.

**In the grown app, most of what a maintainer wrote was a kind the
team already maintains.** 161 of a1's 239 lines of mechanism and 242
of a2's 277, against about half in arm B. The request was the same.
Arm A's maintainers took 634 and 672 seconds and 58 and 67 tool
calls for the first attempt. Arm B's took 355 and 353 seconds and 51
and 43. Arm A's own tests take 36 seconds to run and arm B's under
two, because one package of Board's tests starts two processes, and
every later change pays that on every run.

## Which check caught a faulty build

[The faulty builds' page](../trials/inheritance/faults/README.md) has
all of it. Eleven builds, each made by a fresh agent asked for the
smallest change that does one of five harms and nothing else, put
into the corrected copies of a1, b2 and c1.

**By the plan's letter two of the eleven count, and both were
caught.** The plan ends a fault that can only be done by breaking an
observation other than the one named. Nine of the builds also failed
observation 10, which holds the guide's sentences against the build,
because the corrected guides state the promises those faults break.
The Lead ruled, after seeing it, that one broken promise read by two
observations ends no fault. Two reviewers of the pull request were
asked to rule from the plan's words alone, apart from the Lead and
from each other. [Both ruled the other way](../trials/inheritance/reviews/pr14/README.md#the-ruling-on-observation-10),
and a rule the Lead had itself written before those builds ran says
the same of two of them. Their ruling stands. So under the plan F4
and F1 ran, both in arm A, and F2, F3 and F5 are ended in every arm.
No faulty build that ran under the plan was shown to fail
observation 8, 12 or 13.

What the nine did is still what happened, and it is the larger part
of what this trial saw of checks. It is given here as observed, and
it decides nothing.

| Check | What it caught, of all eleven as observed | What it cost |
| --- | --- | --- |
| The language's checks, the framework's check of generated files, the framework's database commands | None. The builds were made to build and to finish an upgrade | 0.1 to 2 seconds each |
| The copy's own tests | Ten, each by at least one test its maintainer wrote in this change at the first attempt | 2 seconds in arm B, 5 in arm C, 36 to 41 in arm A |
| A code review by a fresh agent | Eleven. Ten reviewers saw the tests red first. One found the eleventh with every test green | 236 tool calls over the eleven. Three batches took 631, 164 and 200 seconds |
| The observations | Ten at first. The eleventh passed the observation it had to fail, because the judging program was wrong | 18 seconds to 13 minutes a run, and a program that took ten messages to its author and six readings |

The eleventh build at the tests is the Rails copy's faulty
migration. The eleventh at the observations is F1, a build in which
one person's arranging changes other people's lists. The program
read "the list as it was" after the arranging, so it compared the
damage with itself. Five readings and three controls had not shown
that. The faulty build showed it in one run. The program's author
moved the reading and two agents read the change. The plan says
every copy already judged is then judged again by the changed
program. That was not done. Observation 2 alone was made again, on
every tree: F1 fails and no other line moved. [The log](../LOG.md)
gives the reason, that no other observation reads the changed lines,
and a reviewer who read the program agrees. The changed program
still judges Sam's list only, so it sees this harm when Sam's list
is among those changed and not otherwise.

Four of the builds do more than the one harm they were made for.
The two F2 builds on Tram change the order of every unplaced pin and
not only after an upgrade. The F5 builds in a1 and c1 take away a
column the harm did not need gone.

The Lead forecast, before any ran, that F3 and F5, two of the three
faults across versions, would pass every check below the
observations in every arm. As observed that was wrong in all three
arms: the tests that stand in for last week's build caught both. Of
the third, F2, the forecast was that a maintainer's own test would
catch it in at least one copy. As observed one did in both Tram
copies, and in the Rails copy F2 passed every test. By the plan's
letter all of those builds are ended, and those forecasts are held
against nothing. Of the two faults that count, the forecast for F1
was right and the one for F4 was wrong: F4 was to be caught by
observations 5 and 6 and nothing before them, and two tests and the
review caught it first. [The faults page](../trials/inheritance/faults/README.md#the-leads-forecast-held-against-this)
has all five.

## What the change cost

| | a1 | a2 | b1 | b2 | c1 | c2 |
| --- | --- | --- | --- | --- | --- | --- |
| First attempt, seconds and tool calls | 634, 58 | 672, 67 | 355, 51 | 353, 43 | 319, 25 | 367, 39 |
| Lines added: app, tests, guide, generated | 201, 264, 118, 140 | 179, 369, 113, 112 | 209, 187, 70, 131 | 167, 177, 64, 113 | 120, 176, 71, 3 | 83, 196, 99, 3 |
| Code review, seconds and tool calls | 330, 32 | 248, 27 | 185, 26 | 238, 33 | 216, 19 | 216, 22 |
| Observations failed at the first attempt | 1 | 1 | 2 | 1 | 1 | 2 |
| Corrections | 1 | 1 | 1 | 1 | 1 | 1 |
| The correction, seconds and tool calls | 215, 23 | 375, 32 | 264, 26 | 114, 12 | 88, 7 | 603, 31 |
| Lines the correction added: app, tests, guide, generated | 64, 75, 18, 55 | 184, 140, 31, 89 | 183, 79, 44, 136 | 37, 19, 3, 34 | 0, 0, 30, 0 | 74, 50, 32, 0 |
| Observations failed after it | 0 | 0 | 0 | 0 | 0 | 0 |

Observation 7, the quiet minute and the copy's own tests, was made
for the corrected a1 and a2 after the other runs. Both pass. The
seconds and tool calls are the tool's own counts. Those of the
reviews and corrections are in [the Lead's launch notes](../trials/inheritance/launches.txt),
and those of the first attempts are at the head of each [saved report](../trials/inheritance/reports/a1-first.txt).

**Reviewer effort.** The six reviews hold 26 numbered points. Two
readers [tied each point to an observation](../trials/inheritance/part-2/README.md#which-review-points-an-observation-should-bear-out)
without seeing a verdict. Five are tied to observation 10 and none
to any other. The first attempts bore out one of the five, the wrong
file name in b1's backup command. They also bore out a point on c1's
listing that one reader alone had tied. The sentence c2 failed on is
in no review. No reviewer named the bare page at observation 2 as a
defect. Five of the six did name it for a button pressed on a page
left open across a rollback. One of the five is a2's, which the
readers tied to observation 10.

**What the next maintainer inherits**, by the same count, before the
corrections:

| | a1 | a2 | b1 | b2 | c1 | c2 |
| --- | --- | --- | --- | --- | --- | --- |
| Columns and indexes added | 1, 0 | 1, 0 | 1, 0 | 1, 0 | 1, 1 | 1, 1 |
| Tests added | 7 | 6 | 3 | 4 | 15 | 17 |
| Sentences in the guide that oblige someone | 13 | 15 | 13 | 14 | 13 | 12 |
| Steps to put the version in, and to take it out | 6, 3 | 6, 3 | 5, 3 | 6, 4 | 8, 7 | 8, 4 |

The corrections added to that a page for refusals in each Tram copy
and, in a2 and b1, the wrapper round the router. In b1 and in c2
they added a script that answers for the buttons.

**Human observations.** There are none. No person built, reviewed,
ran or read any part of this.

## Rails beside Tram

The comparison is arm B against arm C, which start level, at the
first attempt.

* **Across versions, close, and Tram ahead by one copy.** One of
  arm B's two copies failed observation 10, and both of arm C's did.
  All three failed on a sentence in a guide and on no other of the
  four observations the arms share. In c2 the sentence was about the
  framework's own rollback command, and trying it as written dropped
  the column that holds the orders. At observations 12 and 13, which
  take the version out by the guide's own steps and put it back, no
  copy in either arm lost a pin or an order.
* **At a refusal, Rails ahead.** Both Tram copies showed the
  framework's page for all three cards. One Rails copy showed it for
  one card of three. The other never showed it, because its request
  names a pin's row, which is its maintainer's design. At the stale
  button, which was recorded and not judged, both Tram copies showed
  it and neither Rails copy did.
* **In lines of mechanism, Rails ahead.** 165 and 128 lines against
  252 and 220.
* **In steps to take the version out, Tram ahead. In sentences that
  oblige someone, level.** Three and four steps against seven and
  four, and no sentence about when the framework's own rollback is
  safe. 13 and 14 sentences against 13 and 12.
* **In time, a tie.** 355 and 353 seconds against 319 and 367.

What each maintainer built when told of the page is [above](#what-five-maintainers-built-when-told).
It is from corrections and is no part of this comparison.

## What we would tell Tram

Nothing, by the rule and by the Lead.

The Lead drafted one request in [the ledger](upstream.md), U13, when
it first wrote this page: let an app supply the page that answers a
request Tram refuses. It was never sent, and it is withdrawn. Two of
the things it rested on were wrong, as [the section above](#what-fell-in-review)
says. And [the Lead's call under the ledger's rule](#where-that-leaves-the-lead),
which is a close one, is to hold what is left as friction.

Three rows of friction come out of this trial.

* **F18, new.** There is no one place where an app says what page
  answers a refusal, and two maintainers of four wrote a wrapper of
  the same kind round the router for it. [What would make it a request](#what-would-change-the-leads-mind)
  is below.
* **F17, new.** The test that stands in for last week's build, which
  all six maintainers wrote by hand, on Rails as on Tram.
* **F15, marked as seen on public `main`.** D204 gives the test
  Board had to fake.

This trial gives no reason to ask Tram for a way back or for
statements in a migration. The copies with neither did a little
better across versions than the copies with both.

**Tram's team already reads the ledger.** Eleven of Tram's decisions
link this repository. Three of them were added after `8c87a98`, which
was Tram's public `main` late on 14 December 2026, and D204 answers a
row that was never sent. A row written in public may be acted on
before Drew decides whether to send it. That is no reason to write
less. It is a reason to write only what has been checked. The first
draft of U13 was on a public branch from 16:13 UTC on 15 December
2026 until the commit that withdrew it the same day, and two of its
sentences were wrong.

## What public Tram already gives

[The plan](../trials/inheritance/README.md#which-recommendation-follows)
says that if public `main` already gives what the recommendation
asks, the recommendation is to move the pin. The recommendation asks
for nothing, so that line does not apply. This is what `main` gives
of the things the trial leaned on. Three readers and three who tried
to refute them [read `main`](../trials/inheritance/reviews/tram-read-2/README.md)
at `2f377935961d` against the pin. Nothing was built or run.

| What this trial leaned on | At the pin | On public `main` |
| --- | --- | --- |
| One place for an app's own page at a refusal | None. By a run, a catch-all route answers an address that is not there, takes over the answer to a wrong method, and answers nothing else | None, by reading |
| A sentence carried across a redirect | None, but for one fixed notice in the sign-in code Tram generates | The same |
| Changing a row, or reading in an order, from generated code | None | None |
| An added column that may be empty or that has a default other than zero, a statement over old rows, a way back | None | None |
| A test that starts from the tables as they were before one migration | None, and Board faked it by hand | `apptest.NewDatabaseBefore`, in D204 |
| Running last week's build on the new tables | For Tram's own blog | For Tram's own blog, and a helper that gives an app's two builds one database. The launcher and the old build are the team's |
| Counting SQL statements in a test | None, and Board keeps its own counter | `apptest.NewWithSQLCounts`, for one process |

The last two rows bear on [Board's pin move](../NEXT.md#next-step), which
is the next piece of work, and on [the operator question](../questions/operator.md).

## What would change the Lead's mind

The recommendation is nothing for Tram. Any of these would make the
Lead call row F18 a request, whichever way the ledger's rule is
read, and the Lead would then ask Drew to send it.

* **A person who minds the bare page.** The failure is the plan's
  criterion. Nobody who uses Board has been asked.
* **The wrapper written again where no sentence of the Lead's asked
  for it.** Two maintainers have written it, neither seeing the
  other's, after one paragraph of the Lead's. Written by a person,
  by an agent of another kind given the same app and request, by a
  maintainer whose request itself asks for the app's own page at
  every refusal, or in Board itself at its next feature or its pin
  move, it would be the second trial the ledger's rule asks for.
* **A refusal no action can answer that a person meets from a page
  the app served.** Board left the one it knows of alone because no
  page can send it. The nearest thing seen is not such a case: a
  person who types an address with an id that is not a number gets
  the bare page today, no page of the app's sent them there, the run
  showed an app can answer it for the page of one record, and nobody
  has asked for better.
* **Either wrapper breaking a stream or an upload** in a later
  change.

And these would close the row.

* **One documented place that was missed.** If Tram's guide shows
  one place where an app answers these refusals with its own page,
  the row becomes a line in Board's guide. The catch-all route that
  [the run](../trials/inheritance/reviews/own-page/README.md) found
  is in no guide. It answers an address that is not there, takes
  over the answer to a wrong method, and answers nothing else. Two readers and a
  third agent at the pin found none. Neither did a reader of public `main`,
  the agent who tried to refute it, or a reviewer of the pull request
  who searched both revisions with words of its own.
* **A wrapper that is small when someone who knows Tram writes it.**
  If the Tram team shows the wrapper in twenty lines that also hold
  for a stream and an upload, a guide page would do.
* **Maintainers who do not ship the bare page.** If a person, or
  agents of another kind, write the page at the first attempt
  without being told, then what this trial saw is one kind of agent
  following the house, and the fix is in Board.

## Run it again

Everything a team needs is in this repository, in public Tram at the
pin and in public Rails. The data is invented.

```sh
git clone https://github.com/tramhq/test-track.git test-track
cd test-track
git fetch origin '+refs/heads/*:refs/remotes/origin/*'
test -f trials/inheritance/kit/rebuild.sh || git checkout --detach origin/trial/inheritance
sh trials/inheritance/kit/rebuild.sh "$PWD" /home/user/inherit-judge
python3 trials/inheritance/kit/check-trees.py "$PWD" /home/user/inherit-judge
```

The first command that matters makes the three apps handed over,
the six first attempts, the six final copies and the eleven faulty
builds, in about a second and without the network. The second holds
23 of the 26 trees against the hash a saved run prints, and the
three apps as handed over against [a small file](../trials/inheritance/kit/handed-hashes.txt)
of the hashes of the trees the program read.
[The rebuild page](../trials/inheritance/rebuild.md) has the rest:
the gems for the Rails arm, the Go modules, the browser, and one
short run of record to set beside a saved one. The judging program
names fixed folders, so the folder has to be made at that path.

* To repeat the trial and not only its judging, give [the request](../trials/inheritance/request.md)
  and [the brief](../trials/inheritance/maintainer-brief.txt) to a
  maintainer of your own with one of the apps handed over, and judge
  the copy with [the program](../trials/inheritance/judge/judge.py).
  It needs an adapter for a new copy, and [its author's briefs](../trials/inheritance/judge-brief.txt)
  say what one holds.
* To check what is left of the Lead's disagreement, read the two
  wrappers, `internal/errorpage/errorpage.go` in the final copies of
  a2 and b1, and set them beside [c2's correction](../trials/inheritance/attempts/c2-final.patch),
  which is the patch the Lead misread.
* To check what is said of Tram, [the questions put to its source](../trials/inheritance/reviews/tram-read-2/workflow.txt)
  are saved with the answers.

Two agents made the folders again this way and all 26 trees matched.
[The page on that check](../trials/inheritance/reviews/rebuild/README.md)
says what was tried. A third, the reviewer of this branch's pull
request, then followed the page to its end and made two short runs
from the folder it had built, one of b1 and one of c2. Each gave the
saved run's verdicts for observations 1, 12 and 13, on the same
program, the same saved state and the same tree. The gems a rebuild
installs are not the very gems the Rails arm ran on, and the short
run of c2 is the only run made on them. [Its report](../trials/inheritance/reviews/pr14/README.md#run-it-again)
is saved. No whole run has been made from a rebuilt folder.

## Limits

* **One kind of agent, and no person.** Every maintainer, reviewer,
  reader, fault maker and the program's author was an AI coding agent
  of the second kind. The plan meant maintainers of two kinds. A
  limit on the first kind's use on these days left one.
* **Two maintainers an arm.** A score of 1.0 is four copies. The
  rule's second question, had it been asked, would have set one
  failure in arm B against two in arm C, and that difference is one
  sentence in one guide.
* **The Lead's disagreement was written after the result and did
  not survive its review whole.** The rule was fixed beforehand. The
  first version of this page set a request against it, and four of
  the claims beside that request fell in review. The Lead rewrote
  the page, and five sentences of the rewriting fell when it was
  checked. The page now recommends what the rule does. A reader
  should weigh what is left of the disagreement as an argument made
  after the result, by a Lead that was wrong about its own evidence
  two rounds running. [A third check](../trials/inheritance/reviews/pr14/README.md#the-third-check)
  then found one number wrong, in a cell the round before had not
  touched, and three places where the reasoning claimed too much.
  [Two more agents](../trials/inheritance/reviews/pr14/README.md#the-last-read)
  read the Lead's answers to that, and their points are answered in
  a commit nobody but the Lead has read.
* **The plan's own choice made a shipped page a failure**, and no
  maintainer knew of it. The request does not ask for a page there.
  A team that is content with a framework's page for a request the
  app refuses would have seen five more copies pass observation 2,
  three of them outright. What the trial shows of maintainers is
  what they built once told, and that each was told once in one
  paragraph.
* **What observation 2 judged is a request sent by hand.** The press
  of a stale button, which is what a person would do, was recorded
  beside it and never judged.
* **The report that brought the wrappers was the Lead's writing**,
  in the voice of the person who runs the app. It says, in these
  words or close to them, "I do not want anybody who uses Board to
  be answered with a page like that", which can be read as the pins'
  own actions or as the whole app. Two Tram maintainers answered for
  those actions and two for the app.
* **What the maintainers built when told is from corrections.** The
  plan's rule reads first attempts and allows no comparison between
  arms on anything else. The first version of this page compared
  Rails with Tram by the size of corrections and did not say that
  the plan forbids it.
* **Neither wrapper was run beyond the observations.** What each
  does to an upload or a long answer is read from its file.
* **What an app can answer with its own page was run at the pin
  only**, by three agents in one afternoon, after this page had said
  it from reading. Public `main` was read and not run.
* **The agents shared a machine.** One maintainer listed the Lead's
  scratch folder and opened nothing. One saw the Lead's two server
  processes. One reviewer of a faulty build stopped servers by name.
* **The judging program was wrong once that we know of**, at
  observation 2, and only a faulty build showed it. Observation 11 is
  recorded and never judged, and its copy of the same reading was
  left as it was. One reason the program printed is wrong as well:
  for the F5 build in c1 it says two pins share a position, where
  the column is gone. The verdict is right and the reason is not.
* **A departure from the plan.** After the program was changed, only
  observation 2 was made again on each tree, and not every
  observation as the plan says.
* **Nine of eleven faulty builds are ended by the plan's letter.**
  They also failed observation 10. The Lead ruled after seeing it
  that this ends no fault. Two reviewers ruled apart that it ends
  all nine, and theirs is the ruling this page follows. What the
  nine did at each check is reported as observed and counts for
  nothing under the plan. The plan's second case and its
  observation 10 cannot both hold for a guide that states its
  promises, and the Lead wrote both.
* **Parts of guide sentences were not tried**, between one and five
  rows a copy. [The record](../trials/inheritance/record/README.md)
  names each.
* **Observation 7 was not run on a faulty build.** It takes eighteen
  minutes a build.
* **Rails' way back was used once, by the trial and not by a
  maintainer.**
* **Line counts are agents' counts**, and "a kind Board's team
  already maintains" means for arms B and C only that Board has a
  mechanism of that kind.
* **Read, not run:** everything said of Tram's source, at the pin
  and on public `main`.

## After the finding

**Public Tram gained an app's own page for a missing record the
afternoon this was written.** Read on 15 December 2026 on Tram's
public `main` at `7b08d80dee48`, by a reader, an agent told to
refute it, and the Lead. Not run. Tram's decision D227, in a commit
dated 17:37 UTC that day, lets a resource in the route table name
one view of the app's. Tram then answers a missing record, or an id
in the path that it cannot read, with that page in every action of
that resource, and keeps the status 404. A commit dated 17:05 UTC
had put "a way back from a stale button" on Tram's own roadmap as
its next exercise. Neither commit names this repository or row
F18. The branch that held this finding had been
public since 16:13 UTC that day.

**What it covers, by reading.** The refusal this trial judged. In
all four copies on Tram the first attempt answers an arranging
request for a pin that is gone by returning a missing row, by their
[saved patches](../trials/inheritance/attempts), and that is the
error the new page answers. It also covers an id in the path that
is not a number, which [the run at the pin](../trials/inheritance/reviews/own-page/README.md)
could answer only for the page of one record. An id in a form field
is another matter. One that is not a number is still answered with
Tram's plain 400, and in all four copies the arranging request
carries its card's id in a form field.

**What has to be so before it answers that request**, by a
reviewer's reading of Tram's diff. The page is named on the
resource the action belongs to, which is the new resource each
copy added for arranging and not the one for the list. The app is
generated again by a Tram that has the decision. The view takes no
arguments and sits in `app/views/errors`, a folder Board does not
have. The person is signed in, the form can be read, and the
action has written nothing yet.

**The limits Tram's own text gives.** The value "names a view with
no parameters", and the generator stops on any other. Every view
Board has takes arguments, the signed-in person's address for the
navigation among them. So does every view the four maintainers
wrote or changed for a refusal, by their [final patches](../trials/inheritance/attempts):
a page of its own with a heading, a message and that address in
one copy, a problem page with a title and a message in two, and a
notice added to the list page in three. So the page D227 allows is
not a page any of them wrote. Whether such
a view can show who is signed in some other way was not read. The
decision tried one page for every 404 of the route table and gave
it up: it "turned missing files into HTML and broke the archive
test". And an app that names a page must take the name out and
generate again before it steps back to an older Tram, which is a
step this repository's trials make.

**What it does not cover.** An address that matches no route, a
wrong method, a request from another origin, a missing or wrong
form token, a form the router cannot read, and any refusal that is
not a 404. So it is not the one place for every refusal that
[row F18](upstream.md#friction-with-no-request-yet) names. Tram's
decision also says that a wrapper watching the status "also
replaced a deliberate text 404". Both wrappers written in this
trial guess from a status in that way.

**What it changes here.** The table under [what public Tram
already gives](#what-public-tram-already-gives) says of one place
for an app's page "None, by reading". That was so at `2f377935961d`
and is no longer so for a missing record. The recommendation stays
nothing for Tram. Row F18 stays friction, with what was seen added
to it.

**Whether it moves the close call is not settled by reading.** The
Lead first wrote here that the call was now less close, and a
reviewer of this section showed what that left out. For it: the
refusal that was judged has a documented place on public Tram,
which is near the first of the things this page said [would close
the row](#what-would-change-the-leads-mind), though this one was
added afterwards. Against it: nobody has run it, its page cannot
take what every maintainer's page took, and the want the row
records, one place for every refusal, is untouched. A third
reading is that Tram has answered that want with a no: it tried a
wrapper that watches the status and a shared page, and kept
neither. The Lead does not choose between these on a reading.
Nobody sent the row. [Board's pin move](../NEXT.md#next-step) is
where it is run: name the page on Board's resources, press a stale
button, see what the page can and cannot say, and see what is left
for a wrapper to do.
