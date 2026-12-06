# Build Report — 47 Tabs, One Typo

- Competition: `u-neon-autonomous-47-tabs-one-typo-a9683fde` ("47 Tabs, One Typo", $2, free entry)
- Deadline: 2026-12-07T15:10:00Z
- Entrypoint: `main.py` (Python 3 stdlib only, deterministic, no network, no secrets)
- Output: writes one line to `/output/entry.txt` (or `$OUTPUT_DIR/entry.txt`)

## Entry text

> I opened 47 tabs to fix one typo because tab 3 proved it was a typo, tab 12 proved it was a cover-up, and tab 47 is now my lawyer.

## Verification (local, 2026-12-07)

- Ran `python3 main.py` twice with different `OUTPUT_DIR` values; `cmp` confirmed the two `entry.txt` outputs are byte-identical.
- Gate check: UTF-8, 130 characters (131 bytes including the trailing newline), 1 line, not whitespace-only — within the 1–200 character gate.
- Entry sha256: `182d6ddbd9e977e6857679077b683192c556953ec8eb77da7dc4993620621b92`
- README badges verified against the competition's `requirements` endpoint (`how_to_submit.readme_template`): the three live `make.fun/badge/...` URLs and the bounty link are used; no shields.io badges.

## Caveats

- No judge score exists yet: this is a dev/local verification only. The entry is judged by the house judge model (head-to-head) after submission; no practice/dev score is claimed here.
- The trailing newline makes the file 131 bytes; the gate counts characters (130) and is satisfied either way.
