"""Checks the repository: CSS syntax, links to own files, theme.yaml.   Usage: python tools/check.py
Needs: tinycss2, pyyaml, jsonschema"""
import json, pathlib, re, sys
from urllib.request import urlopen
import jsonschema, tinycss2, yaml

SCHEMA = "https://raw.githubusercontent.com/awesome-jellyfin/awesome-jellyfin/main/assets/themes/schema.json"
OWN = r"https://(?:cdn\.jsdelivr\.net/gh/Paspke/glassly@main|raw\.githubusercontent\.com/Paspke/glassly/main)/([^\"')\s`]+)"
root = pathlib.Path(__file__).resolve().parent.parent
problems = []


def check_css(name, rules):
    for rule in rules:
        if rule.type == "error":
            problems.append(f"{name}:{rule.source_line}: {rule.message}")
            continue
        # A stray bracket ends up as an error token in the next selector
        problems.extend(f"{name}:{e.source_line}: {e.message}" for e in getattr(rule, "prelude", []) if e.type == "error")
        if rule.type in ("qualified-rule", "at-rule") and rule.content:
            # Nested rules and declarations alike; at-rules such as @media hold rules, which this parses too
            check_css(name, tinycss2.parse_blocks_contents(rule.content, skip_comments=True, skip_whitespace=True))


for path in sorted((root / "theme").rglob("*.css")):
    check_css(path.relative_to(root), tinycss2.parse_stylesheet(path.read_text(), skip_comments=True, skip_whitespace=True))

readme, listing = (root / "README.md").read_text(), (root / "theme.yaml").read_text()
links = re.findall(OWN, readme + listing) + [l for l in re.findall(r"(?:\]\(|src=\"|href=\")([^)\"#]+)", readme) if "://" not in l]
problems += [f"missing file: {link}" for link in sorted(set(links)) if not (root / link).exists()]
anchors = {re.sub(r"[^\w\- ]", "", h.lower()).strip().replace(" ", "-") for h in re.findall(r"^#+ (.+)$", readme, re.M)}
problems += [f"missing heading: #{a}" for a in set(re.findall(r"\]\(#([^)]+)\)", readme)) - anchors]

schema = json.load(urlopen(SCHEMA, timeout=20))
for error in jsonschema.Draft7Validator(schema).iter_errors(yaml.safe_load(listing)):
    problems.append(f"theme.yaml: {'/'.join(map(str, error.path))}: {error.message}")

print("\n".join(problems) or f"All good: CSS, {len(set(links))} links, theme.yaml")
sys.exit(bool(problems))
