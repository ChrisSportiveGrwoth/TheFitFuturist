#!/usr/bin/env python3
"""Copy the Claude training skill into the plugin folder the Claude directory reads.

The skill in claude-skills/tff-trainingsplan-skill/ stays the only place to edit.
The directory only accepts known frontmatter keys, so the copy keeps `name` and
`description` in SKILL.md and has no frontmatter in the goal files. The text below
the frontmatter is copied unchanged; author, version and license are in plugin.json.
Run from anywhere:  python3 claude-plugins/build-plugin.py          (build)
                    python3 claude-plugins/build-plugin.py --check  (verify only)
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
SRC = ROOT.parent / "claude-skills/tff-trainingsplan-skill"
PLUGIN = ROOT / "tff-training-plan"
FILES = ["SKILL.md", "assessment.json", "goals/runner.md", "goals/strength.md", "goals/mixed.md"]

skill = (SRC / "SKILL.md").read_text(encoding="utf-8")
name = re.search(r"^name: (\S+)$", skill, re.M)[1]
version = re.search(r"^version: (\S+)$", skill, re.M)[1]
dest = PLUGIN / "skills" / name
manifest_path = PLUGIN / ".claude-plugin/plugin.json"
manifest = json.loads(manifest_path.read_text(encoding="utf-8"))



def plugin_copy(f):
    """File content as it belongs in the plugin: same text, reduced frontmatter."""
    text = (SRC / f).read_text(encoding="utf-8")
    head = re.match(r"---\n(.*?)\n---\n+", text, re.S)
    if not head:
        return text
    body = text[head.end():]
    keep = [l for l in head[1].split("\n") if l.startswith(("name: ", "description: "))]
    return "---\n" + "\n".join(keep) + "\n---\n\n" + body if keep else body


if "--check" in sys.argv:
    bad = [f for f in FILES if not (dest / f).is_file() or (dest / f).read_text(encoding="utf-8") != plugin_copy(f)]
    extra = [str(p.relative_to(dest)) for p in dest.rglob("*") if p.is_file() and str(p.relative_to(dest)) not in FILES]
    if bad or extra or manifest["version"] != version:
        sys.exit(f"plugin out of date: differs={bad} extra={extra} version={manifest['version']} skill={version}")
    print(f"plugin matches the skill, version {version}")
else:
    for f in FILES:
        (dest / f).parent.mkdir(parents=True, exist_ok=True)
        (dest / f).write_text(plugin_copy(f), encoding="utf-8")
    manifest["version"] = version
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"built {dest.relative_to(ROOT.parent)}, version {version}")
