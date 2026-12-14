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
 ("kind: non-ascii allowed", 'if not (name.isascii() and domain.isascii()):\n        return "other"', 'if False:\n        return "other"'),
 ("kind: any github.com passes", '(name, domain) in NO_REPLY', 'domain in ("github.com", "anthropic.com")'),
 ("kind: invented endings off", 'if domain.rpartition(".")[2] in INVENTED_ENDINGS:\n        return "invented"', 'if False:\n        return "invented"'),
 ("kind: invented sites off", 'if any(domain == site or domain.endswith("." + site) for site in INVENTED_SITES):\n        return "invented"', 'if False:\n        return "invented"'),
 ("kind: endswith without dot", 'domain.endswith("." + site)', 'domain.endswith(site)'),
 ("kind: noreply domain suffix", 'if domain == NO_REPLY_DOMAIN or', 'if domain.startswith(NO_REPLY_DOMAIN) or'),
 ("addresses: version check off", 'if not (last.isalpha() or last.lower().startswith("xn--")):\n            continue', 'if False:\n            continue'),
 ("addresses: one-word host check off", 'if not name or "." not in domain or len(last) < 2:', 'if not name or len(last) < 2:'),
 ("addresses: empty name allowed", 'if not name or "." not in domain', 'if "." not in domain'),
 ("addresses: link part check off", 'if name.startswith("//") or (text[end:end + 1] == ":" and text[end + 1:end + 2].strip()):', 'if (text[end:end + 1] == ":" and text[end + 1:end + 2].strip()):'),
 ("addresses: remote check off", 'if name.startswith("//") or (text[end:end + 1] == ":" and text[end + 1:end + 2].strip()):', 'if name.startswith("//"):'),
 ("addresses: remote check too wide", 'text[end:end + 1] == ":" and text[end + 1:end + 2].strip()', 'text[end:end + 1] == ":"'),
 ("addresses: quotes stop the name", 'text[start - 1] in "<>(),;:@"', 'text[start - 1] in "<>(),;:@\\""'),
 ("addresses: domain not stripped", 'text[at + 1:end].strip(".-")', 'text[at + 1:end]'),
 ("names_someone: bracket address not judged", 'if address and (not name or kind(name, domain) != "no-reply"):\n            return True', 'if False:\n            return True'),
 ("names_someone: invented allowed for authors", 'return any(kind(*found) != "no-reply" for found in addresses(line))', 'return any(kind(*found) == "other" for found in addresses(line))'),
 ("names_someone: rest of line not read", 'return any(kind(*found) != "no-reply" for found in addresses(line))', 'return False'),
 ("history: replace refs honoured", 'env=dict(os.environ, GIT_NO_REPLACE_OBJECTS="1")', 'env=dict(os.environ)'),
 ("history: parents not followed", 'waiting.append(line[len("parent "):].strip())', 'pass'),
 ("history: first parent only", 'for line in text.partition("\\n\\n")[0].split("\\n"):\n                if line.startswith("parent "):\n                    waiting.append(line[len("parent "):].strip())', 'for line in text.partition("\\n\\n")[0].split("\\n"):\n                if line.startswith("parent "):\n                    waiting.append(line[len("parent "):].strip())\n                    break'),
 ("history: missing object skipped", 'raise Inconclusive(f"commit {name[:12]} is in this history and not in this clone, so its "\n                                   "addresses cannot be read. Fetch the full history, then run this again.")', 'continue'),
 ("history: strict decoding", '.decode("utf-8", "replace")', '.decode("utf-8")'),
 ("check: author not read", 'places["author line"] |= names_someone(line[len("author "):])', 'pass'),
 ("check: committer not read", 'places["committer line"] |= names_someone(line[len("committer "):])', 'pass'),
 ("check: other headers not read", 'places["other headers"] |= any(kind(*found) == "other" for found in addresses(line))', 'pass'),
 ("check: message not read", 'places["message"] = any(kind(*found) == "other" for found in addresses(message))', 'pass'),
 ("check: invented in message fails", 'places["message"] = any(kind(*found) == "other" for found in addresses(message))', 'places["message"] = any(kind(*found) != "no-reply" for found in addresses(message))'),
 ("check: accepted list ignored", 'if any(name.startswith(prefix) for prefix in read_by_hand):', 'if False:'),
 ("check: short accepted prefix counts", '[0-9a-f]{12,64}', '[0-9a-f]{7,64}'),
 ("check: hosted merge message off", 'elif name == hosted_merge:', 'elif False:'),
 ("check: hosted merge on any event", 'if os.environ.get("GITHUB_EVENT_NAME") == "pull_request":', 'if True:'),
 ("identity: asked in hosted check", 'if os.environ.get("GITHUB_ACTIONS") == "true":', 'if False:'),
 ("identity: never asked", 'if os.environ.get("GITHUB_ACTIONS") == "true":', 'if True:'),
 ("identity: role setting not named", 'for key in (f"{role}.email", "user.email"):', 'for key in ("user.email",):'),
 ("check: places not named", "f\"{' and '.join(wrong)}. If the commit", "f\"somewhere. If the commit"),
 ("identity: pin not required", 'if not own or not own[-1]:', 'if False:'),
 ("identity: global counts as the checkout's own", 'OWN = ("local", "worktree")', 'OWN = ("local", "worktree", "global")'),
 ("identity: empty pin counts", 'if not own or not own[-1]:', 'if not own:'),
 ("identity: committer not asked", 'for role in ("author", "committer"):\n        line = would_write(root, role)', 'for role in ("author",):\n        line = would_write(root, role)'),
 ("identity: author not asked", 'for role in ("author", "committer"):\n        line = would_write(root, role)', 'for role in ("committer",):\n        line = would_write(root, role)'),
 ("identity: address not judged", 'if address and (not local or kind(local, domain) != "no-reply"):', 'if False:'),
 ("identity: name not judged", 'if any(kind(*found) != "no-reply" for found in addresses(name)):', 'if False:'),
 ("identity: variable for the address not named first", 'if os.environ.get(variable, "").strip():\n            return (f"the variable {variable}", "No setting', 'if False:\n            return (f"the variable {variable}", "No setting'),
 ("identity: variable for the name not named first", 'if os.environ.get(variable, "").strip():\n            return f"the variable {variable}", "Unset it', 'if False:\n            return f"the variable {variable}", "Unset it'),
 ("identity: role's name setting not named", 'for key in (f"{role}.name", "user.name"):', 'for key in ("user.name",):'),
 ("identity: EMAIL not named", '"the variable EMAIL" if os.environ.get("EMAIL", "").strip() else "the machine\'s own name"', '"the machine\'s own name"'),
 ("identity: environment's settings not told apart", 'if found[0] == "command":', 'if False:'),
 ("identity: the first value wins", '(found[-1][0], found[-1][1].strip()) if found', '(found[0][0], found[0][1].strip()) if found'),
 ("identity: what a pin would cure is reported apart", 'if cured:\n                pin_would_cure.add(where)', 'if False:\n                pin_would_cure.add(where)'),
 ("identity: what stands now not said", 'if pin_would_cure:', 'if False:'),
 ("identity: empty pin not told apart", 'if own:\n            why = "The one it sets is empty."', 'if False:\n            why = "The one it sets is empty."'),
 ("identity: nothing set not told apart", 'elif held:\n            why', 'elif True:\n            why'),
 ("summary: waived not said", '(f" but {waived} accepted by hand" if waived else "")', '""'),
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
