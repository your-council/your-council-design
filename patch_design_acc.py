from pathlib import Path

p = Path("DESIGN.md")
s = p.read_text(encoding="utf-8")

pairs = [
    (
        "Panels are authored open and readable without JS; `js/components.js` applies the collapsed state. Trigger titles",
        "Panels are authored open and readable without JS; `js/components.js` collapses every panel on load, so all accordions start closed. Trigger titles",
    ),
    (
        "- The accordion is a real button with `aria-expanded` and `aria-controls` inside a heading; its content is in the DOM in the markup, not injected by script.",
        "- The accordion is a real button with `aria-expanded` and `aria-controls` inside a heading; its content is in the DOM in the markup, not injected by script. Panels are authored open and collapsed by JS on load, so all accordions start closed.",
    ),
    ("Last updated: 2026-12-22", "Last updated: 2026-12-24"),
]

for old, new in pairs:
    assert old in s, f"not found: {old[:50]}"
    s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("patched")
