#!/usr/bin/env python3
"""Check Modularis document structure and local Markdown links.

Uses only the Python standard library. The checker validates repository
*documentation*, not yet-to-be-implemented Modularis runtime capabilities.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    "README.md",
    "AGENTS.md",
    "CONTRIBUTING.md",
    "SECURITY.md",
    "docs/README.md",
    "docs/product/vision.md",
    "docs/architecture/overview.md",
    "docs/architecture/data-and-api.md",
    "docs/modules/standard.md",
    "docs/modules/catalog.md",
    "docs/modules/integration.md",
    "docs/modules/story-manager.md",
    "docs/modules/user-manager.md",
    "docs/modules/data-exchange.md",
    "docs/nexforge/overview.md",
    "docs/worldweaver/overview.md",
    "docs/ai/overview.md",
    "docs/ai/tool-contracts.md",
    "docs/documentation/standard.md",
    "docs/documentation/center.md",
    "docs/themes/overview.md",
    "docs/i18n/overview.md",
    "docs/updates/github-update-system.md",
    "docs/security/overview.md",
    "docs/governance/provenance.md",
    "docs/governance/decisions.md",
    "docs/roadmap.md",
    "docs/en/overview.md",
)
# Inline link capture excluding absolute schemes, mailto and pure anchors.
LINK = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
FENCE = re.compile(r"^\s*`{3,}")
failures: list[str] = []

for rel in REQUIRED:
    if not (ROOT / rel).is_file():
        failures.append(f"required file missing: {rel}")

for md in sorted(ROOT.rglob("*.md")):
    if any(p in {"node_modules", ".git", "dist", "build"} for p in md.parts):
        continue
    in_code = False
    for line_no, line in enumerate(md.read_text(encoding="utf-8").splitlines(), 1):
        if FENCE.match(line):
            in_code = not in_code
            continue
        if in_code:
            continue
        for match in LINK.finditer(line):
            raw = match.group(1).strip().split(" ", 1)[0].strip("<>")
            if not raw or raw.startswith(("#", "/", "http:", "https:", "mailto:", "data:")):
                continue
            path = unquote(raw.split("#", 1)[0].split("?", 1)[0])
            if not path:
                continue
            target = (md.parent / path).resolve()
            try:
                target.relative_to(ROOT)
            except ValueError:
                failures.append(f"{md.relative_to(ROOT)}:{line_no}: link escapes repository: {raw}")
                continue
            if not target.exists():
                failures.append(f"{md.relative_to(ROOT)}:{line_no}: missing link target: {raw}")

if failures:
    for message in failures:
        print("ERROR:", message, file=sys.stderr)
    print(f"Documentation check failed: {len(failures)} error(s).", file=sys.stderr)
    sys.exit(1)

print(f"Documentation check passed: {len(REQUIRED)} required files, local Markdown links.")
