"""Start the judging program with one thing added, in memory only: wherever the measurement prints the page a
person is shown, by its status, address and heading, it also prints every paragraph of that page. No rule and
no verdict changes, and nothing on disk changes. Arguments are the program's."""
import re
import sys
from html import unescape

from trials.invite import judge

real_looks_like, real_start = judge.looks_like, judge.start


def looks_like(page, old):
    paragraphs = [judge.one_space(unescape(re.sub(r"<[^>]+>", "", found))).replace(old, "<the old code>")
                  for found in re.findall(r"<p[^>]*>(.*?)</p>", page.body, re.DOTALL)]
    return real_looks_like(page, old) + ", with the paragraphs " + (" | ".join(map(repr, paragraphs)) or "none")


def start(*arguments):
    judge.say("ADDED IN MEMORY by out/a2-dev/shown.py: each page a person is shown is printed with its paragraphs "
              "as well as its heading. No rule or verdict is changed")
    return real_start(*arguments)


judge.looks_like, judge.start = looks_like, start
sys.exit(judge.main())
