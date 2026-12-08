# CheatCodes Hub — 28-game merge retaining GTA VI

Version: `2026.12.08.expansion-28games-keep-gta6-61`

- **28 games, 549 active logical effects, 1060 input records, 1814 platform assignments.**
- Preserves **all 61 GTA VI cheats byte-for-byte** from `CheatCodesHub_GTA6_61Codes_Dec08.zip`, with the same IDs, inputs and research labels. SHA-256: `f9f175cd076437ba36606dc789d0c9c0a2ddcee8f8b6245d419bf7ae2d11b029`.
- GTA VI remains **publication-reported, not independently device tested**; two records have conflicting reports.
- Replaces the other 27 game data files with the December 8 expansion research package. Retains original artwork and default fallback assets.
- Updates GTA VI catalog metadata to include its `story` edition, correct 61-count and accurate research status.
- Retains `gta-vi-reports.json` as an **audit-only** file; the real active data is `games/gta-vi.json`. Do not merge or double-count the archived 61 records.
- Updates evidence register and coverage report, and rehashes all manifest-referenced files.

## Deployment

Upload the ZIP **contents, not a containing folder**, into the root of `masheransari/CheatCodes-Hub` on the `main` branch serving GitHub Pages. Preserve file paths; include new `games/*.json` and fallback artwork. Publish the manifest in the same commit as data.

**IMPORTANT:** The Android app must be checked in a staging/preview branch against the v1 decoder and the new 28-game catalog before a live push. The additional `command-templates.json` and `staged-inputs.json` are research-support files outside the active manifest and are not automatically displayed in the app. Published research codes are not guaranteed to work in-game.

## Data validation

Run `python validate_content.py` and `python validate_expansion.py` from the extracted root. These validate structural integrity, hashes, source references, counts, platform and edition scopes, but not real-game functionality or Android runtime compatibility.
