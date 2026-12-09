#!/usr/bin/env python3
"""Verify READMEs, docs, and copy against Spears System / PostHog writing rules.

Usage:
  python3 check-writing.py README.md [DESIGN.md ...]
  python3 check-writing.py docs/
"""
import os
import re
import sys

RULES = [
    ("buzzword", "Replace corporate buzzword with plain language",
     re.compile(r"\b(synergy|leverage|utilize|utilizes|utilized|streamline|streamlined|robust|seamless|seamlessly|holistic|best-in-class|cutting-edge|game-changing|revolutionary|supercharge|world-class|next-generation|turnkey|mission-critical|paradigm)\b", re.I)),
    ("hedge", "Cut hedging or filler phrase; state it directly",
     re.compile(r"\b(it depends|it's complicated|helps you to|enables you to|empowers teams to|allows you to unlock|in order to|basically|simply)\b", re.I)),
    ("fluff-intro", "Cut warm-up intro; get straight to the point",
     re.compile(r"^\s*(introducing|welcome to|in this guide|in this document|as we all know)\b", re.I)),
    ("third-person", 'Address the reader as "you" (or use imperative) instead of third person',
     re.compile(r"\b(the user|users can|developers can)\b", re.I)),
    ("inclusive", "Use allowlist/denylist instead of whitelist/blacklist/blocklist",
     re.compile(r"\b(whitelist|whitelisted|blacklist|blacklisted|blocklist)\b", re.I)),
    ("american-english", "Use American English spelling (PostHog standard)",
     re.compile(r"\b(colour|colours|coloured|colourful|centre|centred|centres|behaviour|behaviours|optimise|optimised|customise|customised|favourite|organise|organised|analyse|analysed)\b", re.I)),
    ("apology-error", "State what failed and how to fix it; no apologies or vague errors",
     re.compile(r"\b(oops|whoops|something went wrong)\b", re.I)),
]

EMOJI_RE = re.compile(
    "["
    "\U0001F300-\U0001F6FF"
    "\U0001F900-\U0001FAFF"
    "\U00002600-\U000027BF"
    "]"
)

TITLE_CASE_COMMON = {
    "About", "Add", "Adding", "Advanced", "All", "And", "Are", "Basic", "Best",
    "Build", "Building", "Check", "Checking", "Code", "Color", "Colors",
    "Command", "Commands", "Common", "Components", "Config", "Configuration",
    "Contributing", "Core", "Create", "Creating", "Custom", "Data", "Default",
    "Deploy", "Deployment", "Design", "Development", "Docs", "Documentation",
    "Error", "Errors", "Example", "Examples", "Feature", "Features", "File",
    "Files", "First", "For", "From", "General", "Get", "Getting", "Guide",
    "Guidelines", "How", "Install", "Installation", "Intro", "Introduction",
    "Key", "Layout", "License", "Local", "Manual", "Mechanics", "Migration",
    "Mode", "Motion", "Notes", "Options", "Overview", "Page", "Pages",
    "Patterns", "Performance", "Principles", "Project", "Quick", "Quickstart",
    "Reference", "Release", "Requirements", "Resources", "Rules", "Running",
    "Script", "Scripts", "Security", "Setup", "Shape", "Space", "Spacing",
    "Start", "Started", "Starting", "Structure", "Style", "Support", "System",
    "Table", "Test", "Testing", "Tests", "The", "Theme", "Themes", "Tips",
    "Tokens", "Tools", "Troubleshooting", "Type", "Typography", "Usage",
    "Using", "Verify", "Voice", "What", "Why", "With", "Workflow", "Writing",
}


def strip_inline_markup(line):
    line = re.sub(r"`[^`]*`", "", line)
    line = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", line)
    line = re.sub(r'"[^"]*"', "", line)
    line = re.sub(r"https?://\S+", "", line)
    return line


def check_heading_case(line):
    m = re.match(r"^\s*#{1,6}\s+(.*)$", line)
    if not m:
        return None
    text = strip_inline_markup(m.group(1)).strip()
    # Allow proper noun product names (PostHog rule: capitalize specific product names)
    text = re.sub(r"\bSpears System\b", "", text)
    words = re.findall(r"[A-Za-z]+", text)
    if len(words) < 2:
        return None
    # Skip first word (always capitalized); flag if any later common word is capitalized
    # unless preceded by colon/dash/slash
    bad = [w for w in words[1:] if w in TITLE_CASE_COMMON]
    if bad:
        return f'Use sentence case in headings (found: {", ".join(bad)})'
    return None


def check_file(path):
    issues = []
    in_fence = False
    with open(path, "r", encoding="utf-8") as f:
        for lineno, raw in enumerate(f, 1):
            stripped = raw.strip()
            if stripped.startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue

            heading_err = check_heading_case(raw)
            if heading_err:
                issues.append((lineno, "sentence-case", heading_err, stripped))

            clean = strip_inline_markup(raw)
            if EMOJI_RE.search(clean):
                issues.append((lineno, "no-emoji", "Remove emoji from docs/README/UI copy", stripped))

            for rule_id, msg, pattern in RULES:
                for m in pattern.finditer(clean):
                    issues.append((lineno, rule_id, f'{msg} ("{m.group(0)}")', stripped))
    return issues


def collect_paths(args):
    paths = []
    for arg in args:
        if os.path.isdir(arg):
            for root, dirs, files in os.walk(arg):
                dirs[:] = [d for d in dirs if not d.startswith(".") and d != "node_modules"]
                for name in sorted(files):
                    if name.endswith(".md"):
                        paths.append(os.path.join(root, name))
        else:
            paths.append(arg)
    return paths


def main():
    args = sys.argv[1:] or (["README.md"] if os.path.exists("README.md") else [])
    if not args:
        print("Usage: python3 check-writing.py <file-or-dir> [...]")
        sys.exit(2)

    paths = collect_paths(args)
    total_issues = 0
    for path in paths:
        issues = check_file(path)
        if issues:
            print(f"=== {path} ({len(issues)} issue{'s' if len(issues) != 1 else ''}) ===")
            for lineno, rule_id, msg, _ in issues:
                print(f"  L{lineno:<4d} [{rule_id}] {msg}")
            total_issues += len(issues)
        else:
            print(f"=== {path}: PASS ===")

    print(f"\nResult: {total_issues} issue{'s' if total_issues != 1 else ''} across {len(paths)} file{'s' if len(paths) != 1 else ''}.")
    sys.exit(1 if total_issues else 0)


if __name__ == "__main__":
    main()
