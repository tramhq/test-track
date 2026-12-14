"""Start the judging program with one rule put back, in memory only: a person's requests carry the
cookies their browser held at sign-in, and what an answer sets is dropped. Arguments are the program's."""
import sys

from trials.invite import judge

real_sign_in = judge.Stage.sign_in


def sign_in(self, *arguments, **named):
    person = real_sign_in(self, *arguments, **named)
    person.at_sign_in = "; ".join(f"{cookie['name']}={cookie['value']}" for cookie in person.page.context.cookies())
    return person


judge.Stage.sign_in = sign_in
judge.Person.cookie = lambda self, url: self.at_sign_in
judge.Person.keep = lambda self, url, lines: None
judge.Person.settle = lambda self: None
print("MUTANT: cookies as captured at sign-in; Set-Cookie of answers the program reads is dropped", flush=True)
sys.exit(judge.main())
