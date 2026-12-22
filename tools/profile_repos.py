"""Keep profile/README.md's Repositories section complete.

    python tools/profile_repos.py           # says what it would change
    python tools/profile_repos.py --write   # changes profile/README.md

Every public, active emkay-voice repo is in the list: a new one is added to the
group it belongs to (by its name), with the repo's own GitHub description; an
archived or deleted one is taken out. The rest is left exactly as it is – the
groups, their order and the descriptions written by hand. A repo can be written
as a short link in another's row ([-snapcast](…)); that counts as listed.

Uses gh (GH_TOKEN in the workflow).
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ORG = "emkay-voice"
README = Path(__file__).resolve().parent.parent / "profile" / "README.md"
LINK = re.compile(r"\(https://github\.com/" + ORG + r"/([A-Za-z0-9._-]+)\)")
SKIP = {".github"}

#: (the start of a group's heading, does a repo name belong there) – the first that matches wins
RULES = [
    ("The manual", lambda n: n in ("manual", "design") or n.endswith("-manual")),
    ("The home", lambda n: n.startswith("ovos-home-plugin-")),
    ("Calendar", lambda n: n.startswith("ovos-calendar-plugin-")),
    ("Emkay Dev", lambda n: n.endswith("-example")),
    ("Teachers", lambda n: n.endswith("-teacher") or n.startswith("ovos-teacher-")),
    ("Learn and practice", lambda n: n.endswith("-practice") or n.endswith("-coach")),
    ("Games and adventures", lambda n: n.startswith("ovos-adventure-plugin-")),
    ("Stories and reading", lambda n: n.endswith("-tales") or n.endswith("-stories")),
    ("Hardware", lambda n: n in ("emkay-bootable", "emkay-kiosk", "emkay-reference", "emkay-brick", "emkay-capsule")),
    ("Models and training", lambda n: n.endswith("-models") or "wakeword" in n),
    ("The app", lambda n: n.startswith("ovos-gui-")),
    ("OVOS skills", lambda n: n.startswith("ovos-skill-")),
    ("OVOS plugins", lambda n: n.startswith("ovos-")),
    ("The app", lambda n: True),
]


def gh_repos():
    out = subprocess.run(["gh", "repo", "list", ORG, "--limit", "1000", "--json",
                          "name,description,isArchived,isPrivate"],
                         capture_output=True, text=True, check=True).stdout
    return {r["name"]: r for r in json.loads(out)}


def text(description):
    """The repo's GitHub description as a row's text: no full stop, no "Made for Emkay …", a lower-case
    start unless a name."""
    t = " ".join((description or "").split()).rstrip(".")
    t = re.sub(r"[.\s]*Made for Emkay, works on any (OpenVoiceOS|OVOS)$", "", t)
    if t and t[0].isupper() and not (len(t) > 1 and (t[1].isupper() or t[1] in "'’")) \
            and not re.match(r"(Emkay|OpenVoiceOS|OVOS|Home Assistant|Mycroft|My Emkay|IKEA|Philips)\b", t):
        t = t[0].lower() + t[1:]
    return t.replace("|", "\\|") or "–"


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()

    s = README.read_text(encoding="utf-8")
    start, end = s.index("\n## Repositories"), s.index("\n## ", s.index("\n## Repositories") + 5)
    section = s[start:end]
    repos = gh_repos()
    active = {n for n, r in repos.items() if not r["isArchived"] and not r["isPrivate"] and n not in SKIP}
    listed = set(LINK.findall(section))

    lines = section.split("\n")
    changes = []

    # out: a row that is about a repo that is gone, or a short link to one
    for name in sorted(listed - active):
        changes.append(f"- {name}: archived or gone, taken out")
        url = f"https://github.com/{ORG}/{name}"
        kept = []
        for line in lines:
            first = LINK.search(line)
            if line.startswith("| [") and first and first.group(1) == name:
                continue                                         # its own row
            line = re.sub(r",\s*\[[^\]]*\]\(" + re.escape(url) + r"\)", "", line)   # a short link in another's
            kept.append(line)
        lines = kept

    # in: each new repo at the end of its group's table
    for name in sorted(active - listed):
        group = next(g for g, rule in RULES if rule(name))
        head = next((i for i, l in enumerate(lines) if l.startswith("### " + group)), None)
        if head is None:
            print(f"? {name}: no group '{group}' in the README", file=sys.stderr)
            continue
        last = head
        for i in range(head + 1, len(lines)):
            if lines[i].startswith("### ") or lines[i].startswith("## "):
                break
            if lines[i].startswith("|"):
                last = i
        row = f"| [{name}](https://github.com/{ORG}/{name}) | {text(repos[name].get('description'))} |"
        lines.insert(last + 1, row)
        changes.append(f"- {name}: added under *{lines[head][4:]}*")

    if not changes:
        print("The list has every repo.")
        return
    print("\n".join(changes))
    if args.write:
        README.write_text(s[:start] + "\n".join(lines) + s[end:], encoding="utf-8")


if __name__ == "__main__":
    main()
