#!/usr/bin/env python3
"""Break bin/check-handoff one line at a time and say which breaks the tests catch.

    python3 reviews/pr9/lead-breaks.py bin/check-handoff

Written by the Lead, an AI coding agent, after the blind reviewer of pull request 9
found 15 of 38 such breaks that no test caught in the first version. Each entry is a
label, a piece of the program's address checks and what replaces it. A copy of bin/
is made for each, so the repository is not touched. A break no test catches is
printed as SURVIVED. A piece the program no longer holds is printed as NO MATCH,
and both count against the exit code.
"""
import shutil, subprocess, sys, tempfile
from pathlib import Path

src = Path(sys.argv[1])
BREAKS = [
 ('kind: non-ascii allowed', 'if not domain.isascii():\n        return "other"', 'if False:\n        return "other"'),
 ('kind: any github.com passes', '(name.lower(), domain) in NO_REPLY', 'domain in ("github.com", "anthropic.com")'),
 ("kind: invented endings off", 'if domain.rpartition(".")[2] in INVENTED_ENDINGS:\n        return "invented"', 'if False:\n        return "invented"'),
 ("kind: invented sites off", 'if any(domain == site or domain.endswith("." + site) for site in INVENTED_SITES):\n        return "invented"', 'if False:\n        return "invented"'),
 ("kind: endswith without dot", 'domain.endswith("." + site)', 'domain.endswith(site)'),
 ('kind: noreply domain suffix', 'if domain == NO_REPLY_DOMAIN:', 'if domain.startswith(NO_REPLY_DOMAIN):'),
 ("addresses: version check off", 'if last[0] in PLAIN_DIGITS:\n            continue', 'if False:\n            continue'),
 ('addresses: one-word host check off', 'if not name or "." not in plain or len(last) < 2:', 'if not name or len(last) < 2:'),
 ('addresses: empty name allowed', 'if not name or "." not in plain', 'if "." not in plain'),
 ('addresses: link part check off', 'if name.startswith("//") or remote(text, end, name):', 'if remote(text, end, name):'),
 ('addresses: remote check off', 'if name.startswith("//") or remote(text, end, name):', 'if name.startswith("//"):'),
 ('addresses: remote check too wide', 'return name == "git" or REMOTE_PATH.match(text, end + 1).group().endswith(".git")', 'return True'),
 ('addresses: quotes stop the name', 'character in "<>(),;:@"', 'character in "<>(),;:@\\""'),
 ('addresses: domain not stripped', 'domain = scanned.strip(".-" + DOT_LIKE + DROPPED)', 'domain = scanned'),
 ("names_someone: bracket address not judged", 'if address and (not name or kind(name, domain) != "no-reply"):\n            return True', 'if False:\n            return True'),
 ("names_someone: invented allowed for authors", 'return any(kind(*found) != "no-reply" for found in addresses(line))', 'return any(kind(*found) == "other" for found in addresses(line))'),
 ("names_someone: rest of line not read", 'return any(kind(*found) != "no-reply" for found in addresses(line))', 'return False'),
 ("history: replace refs honoured", 'env=dict(os.environ, GIT_NO_REPLACE_OBJECTS="1")', 'env=dict(os.environ)'),
 ("history: parents not followed", 'waiting.append(line[len("parent "):].strip())', 'pass'),
 ('history: first parent only', 'for line in texts[0].partition("\\n\\n")[0].split("\\n"):\n                if line.startswith("parent "):\n                    waiting.append(line[len("parent "):].strip())', 'for line in texts[0].partition("\\n\\n")[0].split("\\n"):\n                if line.startswith("parent "):\n                    waiting.append(line[len("parent "):].strip())\n                    break'),
 ("history: missing object skipped", 'raise Inconclusive(f"commit {name[:12]} is in this history and not in this clone, so its "\n                                   "addresses cannot be read. Fetch the full history, then run this again.")', 'continue'),
 ('history: strict decoding', 'texts = [raw.decode("utf-8", "replace")]', 'texts = [raw.decode("utf-8")]'),
 ("check: author not read", 'places["author line"] |= names_someone(line[len("author "):])', 'pass'),
 ("check: committer not read", 'places["committer line"] |= names_someone(line[len("committer "):])', 'pass'),
 ("check: other headers not read", 'places["other headers"] |= any(kind(*found) == "other" for found in addresses(line))', 'pass'),
 ('check: message not read', 'places["message"] |= any(kind(*found) == "other" for found in addresses(message))', 'pass'),
 ('check: invented in message fails', 'places["message"] |= any(kind(*found) == "other" for found in addresses(message))', 'places["message"] |= any(kind(*found) != "no-reply" for found in addresses(message))'),
 ("check: accepted list ignored", 'if any(name.startswith(prefix) for prefix in read_by_hand):', 'if False:'),
 ("check: short accepted prefix counts", '[0-9a-f]{12,64}', '[0-9a-f]{7,64}'),
 ("check: hosted merge message off", 'elif name == hosted_merge:', 'elif False:'),
 ("check: hosted merge on any event", 'if os.environ.get("GITHUB_EVENT_NAME") == "pull_request":', 'if True:'),
 ("identity: asked in hosted check", 'if os.environ.get("GITHUB_ACTIONS") == "true":', 'if False:'),
 ("identity: never asked", 'if os.environ.get("GITHUB_ACTIONS") == "true":', 'if True:'),
 ("identity: role setting not named", 'for key in (f"{role}.email", "user.email"):', 'for key in ("user.email",):'),
 ("check: places not named", "f\"{' and '.join(wrong)}. If the commit", "f\"somewhere. If the commit"),
 ('identity: pin not required', 'if not own or not own[-1][2].strip():', 'if False:'),
 ("identity: global counts as the checkout's own", 'OWN = ("local", "worktree")', 'OWN = ("local", "worktree", "global")'),
 ('identity: empty pin counts', 'if not own or not own[-1][2].strip():', 'if not own:'),
 ("identity: committer not asked", 'for role in ("author", "committer"):\n        line = would_write(root, role)', 'for role in ("author",):\n        line = would_write(root, role)'),
 ("identity: author not asked", 'for role in ("author", "committer"):\n        line = would_write(root, role)', 'for role in ("committer",):\n        line = would_write(root, role)'),
 ("identity: address not judged", 'if address and (not local or kind(local, domain) != "no-reply"):', 'if False:'),
 ('identity: name not judged', 'if any(kind(*found) != "no-reply" for text in as_shown for found in addresses(text)):', 'if False:'),
 ("identity: variable for the address not named first", 'if os.environ.get(variable, "").strip():\n            return (f"the variable {variable}", "No setting', 'if False:\n            return (f"the variable {variable}", "No setting'),
 ('identity: variable for the name not named first', 'if os.environ.get(variable, "").strip():\n            return f"the variable {variable}", f"Unset it', 'if False:\n            return f"the variable {variable}", f"Unset it'),
 ("identity: role's name setting not named", 'for key in (f"{role}.name", "user.name"):', 'for key in ("user.name",):'),
 ("identity: EMAIL not named", '"the variable EMAIL" if os.environ.get("EMAIL", "").strip() else "the machine\'s own name"', '"the machine\'s own name"'),
 ("identity: environment's settings not told apart", 'if found[0] == "command":', 'if False:'),
 ('identity: the first value wins', '(found[-1][0], found[-1][1], found[-1][2].strip()) if found', '(found[0][0], found[0][1], found[0][2].strip()) if found'),
 ("identity: what a pin would cure is reported apart", 'if cured:\n                pin_would_cure.add(where)', 'if False:\n                pin_would_cure.add(where)'),
 ("identity: what stands now not said", 'if pin_would_cure:', 'if False:'),
 ("identity: empty pin not told apart", 'if own:\n            why = "The one it sets is empty."', 'if False:\n            why = "The one it sets is empty."'),
 ("identity: nothing set not told apart", 'elif held:\n            why', 'elif True:\n            why'),
 ("summary: waived not said", '(f" but {waived} accepted by hand" if waived else "")', '""'),
 # Added for the second round. Each label starts with its point in defeat.txt and round-2.md.
 ('D1 remote: any word after the colon', 'return name == "git" or REMOTE_PATH.match(text, end + 1).group().endswith(".git")', 'return bool(REMOTE_PATH.match(text, end + 1).group())'),
 ('D1 remote: a slash, as the second round had it', 'return name == "git" or REMOTE_PATH.match(text, end + 1).group().endswith(".git")', 'return "/" in REMOTE_PATH.match(text, end + 1).group()'),
 ('D2 history: encoding header ignored', 'return shown(raw, named.group(1).decode("ascii", "replace") if named else "utf-8")', 'return shown(raw, "utf-8")'),
 ('D2 history: the named reading alone', 'texts.append(raw.decode(codec, "replace"))', 'texts[0] = raw.decode(codec, "replace")'),
 ('D2 history: unknown encoding stops the check', 'except (LookupError, UnicodeError, ValueError):', 'except (UnicodeError, ValueError):'),
 ('D2 identity: the commit encoding not read', 'encoding = git(root, "config", "i18n.commitEncoding").stdout.strip() or "utf-8"', 'encoding = "utf-8"'),
 ('D3 register: split on every line end', 'read(page).split("\\n")', 'read(page).splitlines()'),
 ('D4 domain: odd letters end it', 'text[end] in ".-" + DOT_LIKE + DROPPED)', 'text[end] in ".-")'),
 ('D4 domain: dot-like letters not read as dots', 'plain = domain.translate({**{ord(dot): "." for dot in DOT_LIKE}, **dict.fromkeys(map(ord, DROPPED))})', 'plain = domain'),
 ('D4 domain: odd letters at its ends kept', 'domain = scanned.strip(".-" + DOT_LIKE + DROPPED)', 'domain = scanned.strip(".-")'),
 ('D6 output: mask runs to the end of the scan', 'return domain, begin + len(domain)', 'return domain, end'),
 ('D6 output: printed as it is', 'print(masked(line), file=stream or sys.stdout)', 'print(line, file=stream or sys.stdout)'),
 ('D6 output: invented masked too', 'if start < done or kind(name, domain) != "other":', 'if start < done:'),
 ('D6 output: problems not masked', '    for problem in problems:\n        say(problem)', '    for problem in problems:\n        print(problem)'),
 ('D6 output: inconclusive not masked', 'say(f"INCONCLUSIVE {reason}", sys.stderr)', 'print(f"INCONCLUSIVE {reason}", file=sys.stderr)'),
 ('D7a advice: worktree not named', "{'--worktree ' if scope == 'worktree' else ''}", ''),
 ("D7b advice: environment's name not told apart", 'if found[0] == "command":\n                return (f"{key} in {said(found[0])}"', 'if False:\n                return (f"{key} in {said(found[0])}"'),
 ('D7c advice: plain git config', "else ''}--replace-all {key} {value}", "else ''}{key} {value}"),
 ('D7d advice: included file not named', 'if scope in OWN and named != (root / usual.stdout.strip()).resolve():', 'if False:'),
 ('D7 advice: pin written where it loses', 'note, command = change("user.email", own[-1], "<ID+name@users.noreply.github.com>") if own else', 'note, command = ("", "git config --replace-all user.email <ID+name@users.noreply.github.com>") if own else'),
 ('D7 advice: last step not said', 'AGAIN = "Then run the check again."', 'AGAIN = ""'),
 ('D8 name: quotes outside ASCII part of it', 'return not character.isascii() and unicodedata.category(character)[0] in "PS"', 'return False'),
 ('D8 kind: the name decides everywhere', 'if not domain.isascii():\n        return "other"', 'if not (name.isascii() and domain.isascii()):\n        return "other"'),
 ('D8 kind: any letters at a paired site', 'if name.isascii() and (name.lower(), domain) in NO_REPLY:', 'if (name.lower(), domain) in NO_REPLY:'),
 ('D8 domain: another script not cut off', 'domain = domain[:place].strip(".-")', 'pass'),
 ('D8 domain: cut at a Latin letter', '"LATIN" not in unicodedata.name(character, "")', 'True'),
 ('D8 domain: cut at a letter that reads as ASCII', 'and not unicodedata.normalize("NFKC", character).isascii()', ''),
 ('D8 domain: cut at the start of a label', '(place > label and character.isalpha()', '(character.isalpha()'),
 ('D9 pages: strict reading', 'return path.read_bytes().decode("utf-8", "replace")', 'return path.read_bytes().decode("utf-8")'),
 ('D9 pages: encoding not checked', 'problems.append(f"{name}: not UTF-8. Save it as UTF-8.")', 'pass'),
 # Added for the third round. Each label starts with its point in round-3.md, or the break's
 # number in last-check.txt for a piece of the second round that no test caught.
 ('C1 link: a name past the sign-in part passes', 'if text.startswith("//", start) and any(mark in text[start + 2:at] for mark in "/?#"):', 'if False:'),
 ('C1 link: every name after // is cut', ' and any(mark in text[start + 2:at] for mark in "/?#"):', ':'),
 ('C1 link: a question mark does not end the sign-in part', 'for mark in "/?#"):', 'for mark in "/#"):'),
 ('C1 link: a fragment does not end the sign-in part', 'for mark in "/?#"):', 'for mark in "/?"):'),
 ('C1 link: the name runs back over = and &', 'for mark in "/?#&=") + 1', 'for mark in "/?#") + 1'),
 ('C2 remote: colon test taken out', 'if text[end:end + 1] != ":":\n        return False', 'if False:\n        return False'),
 ('C2 remote: name-is-git test taken out', 'return name == "git" or REMOTE_PATH.match(text, end + 1).group().endswith(".git")', 'return REMOTE_PATH.match(text, end + 1).group().endswith(".git")'),
 ('C2 remote: end-in-.git test taken out', 'return name == "git" or REMOTE_PATH.match(text, end + 1).group().endswith(".git")', 'return name == "git"'),
 ('C2 remote: any name in git', 'return name == "git" or', 'return "git" in name or'),
 ('C3 version: begins-with-a-digit test taken out, the second round back', 'if last[0] in PLAIN_DIGITS:', 'if not last.isalpha():'),
 ('C3 version: a digit of any script', 'if last[0] in PLAIN_DIGITS:', 'if last[0].isdigit():'),
 ('C3 version: any digit in the last part', 'if last[0] in PLAIN_DIGITS:', 'if any(digit in last for digit in PLAIN_DIGITS):'),
 ('C5 pages: a page that cannot be read stops the check', 'except OSError:\n        return ""', 'except ValueError:\n        return ""'),
 ('C5 pages: a page that cannot be read is not named', 'except OSError:\n            # The error', 'except ValueError:\n            # The error'),
 ('C5 output: an error nobody foresaw ends in a traceback', 'except Exception as error:\n        say(stopped(error), sys.stderr)', 'except ZeroDivisionError as error:\n        say(stopped(error), sys.stderr)'),
 ("C5 output: the error's own words", 'stopped on {type(error).__name__}{where}', 'stopped on {error!r}{where}'),
 ('C5 output: the place is outside the program', 'here = [frame for frame in frames if frame.filename == __file__] or frames', 'here = frames'),
 ("C7 git: read in the machine's language", 'capture_output=True, encoding="utf-8", errors="replace")', 'capture_output=True, text=True, errors="replace")'),
 ('C7 names: file calls take the name as read', 'return os.fsdecode(name.encode("utf-8", "surrogateescape"))', 'return name'),
 ("C7 output: written in the machine's language", 'stream.reconfigure(encoding="utf-8", errors="replace")', 'pass'),
 ('M01 name: a symbol outside ASCII is part of it', 'unicodedata.category(character)[0] in "PS"', 'unicodedata.category(character)[0] in "P"'),
 ('M02 mask: begins at the dots before a domain', '    begin += len(scanned) - len(scanned.lstrip(".-" + DOT_LIKE + DROPPED))\n', ''),
 ('M03 domain: its last part found by a plain dot alone', 'label = max(domain.rfind(dot) for dot in "." + DOT_LIKE) + 1', 'label = domain.rfind(".") + 1'),
 ('M04 domain: a hyphen kept before the cut', 'domain = domain[:place].strip(".-")', 'domain = domain[:place]'),
 ('M11 mask: a shape inside a masked one masked again', 'if start < done or kind(name, domain) != "other":', 'if kind(name, domain) != "other":'),
 ('M15 output: usage and inconclusive to standard output', 'print(masked(line), file=stream or sys.stdout)', 'print(masked(line), file=sys.stdout)'),
 ('M16 history: encoding header looked for in the message too', 'raw.partition(b"\\n\\n")[0], re.M)', 'raw, re.M)'),
 ('M21 advice: included path not quoted', '{shlex.quote(str(named))}', '{named}'),
 ('M22 advice: a file the worktree includes not named', 'if scope in OWN and named', 'if scope == "local" and named'),
 ('M23 advice: name from the machine set without --replace-all', 'Set one here: git config --replace-all user.name', 'Set one here: git config user.name'),
 ('M28 identity: the name read in the commit encoding alone', 'as_shown = shown(name.encode(), encoding)', 'as_shown = shown(name.encode(), encoding)[-1:]'),
]
base = src.read_text()
survived, missing = [], []
for label, old, new in BREAKS:
    if old not in base:
        print(f"NO MATCH {label}")
        missing.append(label)
        continue
    with tempfile.TemporaryDirectory() as folder:
        shutil.copytree(src.parent, Path(folder) / "bin")
        (Path(folder) / "bin" / "check-handoff").write_text(base.replace(old, new, 1))
        ran = subprocess.run([sys.executable, "-B", "-m", "unittest", "discover", "-s", str(Path(folder) / "bin")],
                             capture_output=True, text=True)
        print(f"{'caught  ' if ran.returncode else 'SURVIVED'} {label}: {ran.stderr.strip().splitlines()[-1]}")
        if not ran.returncode:
            survived.append(label)
print(f"{len(BREAKS)} breaks, {len(survived)} survived, {len(missing)} with no match")
sys.exit(1 if survived or missing else 0)
