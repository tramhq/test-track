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
 ("addresses: version check off", 'if not (last.isalpha() or last.lower().startswith("xn--")):\n            continue', 'if False:\n            continue'),
 ('addresses: one-word host check off', 'if not name or "." not in plain or len(last) < 2:', 'if not name or len(last) < 2:'),
 ('addresses: empty name allowed', 'if not name or "." not in plain', 'if "." not in plain'),
 ('addresses: link part check off', 'if name.startswith("//") or remote(text, end):', 'if remote(text, end):'),
 ('addresses: remote check off', 'if name.startswith("//") or remote(text, end):', 'if name.startswith("//"):'),
 ('addresses: remote check too wide', 'return "/" in path or path.endswith(".git")', 'return text[end:end + 1] == ":"'),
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
 ('D1 remote: any word after the colon', 'return "/" in path or path.endswith(".git")', 'return bool(path)'),
 ('D1 remote: a slash only', 'return "/" in path or path.endswith(".git")', 'return "/" in path'),
 ('D1 remote: .git only', 'return "/" in path or path.endswith(".git")', 'return path.endswith(".git")'),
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
