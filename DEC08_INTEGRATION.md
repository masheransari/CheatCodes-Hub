# GTA VI December 8, 2026 research update — CheatCodes Hub

This package preserves the existing v1 JSON contract and original artwork and expands GTA VI from 20 to **61 publicly documented inputs**. It does NOT indicate that the developer personally tested any combination. Source agreement does not guarantee independence. The app must show **Reported / Not device tested** rather than Verified.

- Platform IDs: `ps5`, `xbox-series`. No GTA VI Windows PC code input is included because no native PC release has been confirmed.
- The app should parse `inputs[].value` as a comma-delimited sequence, with tokens UP, DOWN, LEFT, RIGHT. Render as directional-pad glyphs, preserving exact order. Do NOT change the source string for copy actions.
- GTA VI activation: open phone using D-pad UP, hold L1+R1 (PS5) or LB+RB (Xbox Series), enter directional sequence. These are preliminary source claims; check gameplay before asserting device-tested.
- Two discrepancies remain: Hauners Rhino Tank input conflict; Cycle Weather unlock-condition conflict. UI should surface researchConflict.
- Add 41 new rows; earlier 20 IDs are preserved for stable favorites.
- This update only changes content. The app in the supplied recording says remote updates are disabled, so adding these files to GitHub by itself will NOT change that installed build. Rebuild bundled assets or enable remote updates first.

## Sources
- https://www.gamesradar.com/games/grand-theft-auto/gta-6-cheats/
- https://www.powerpyx.com/gta-6-all-cheats
- https://www.pcgamer.com/games/grand-theft-auto/gta-6-cheats-list/
- https://github.com/teekamsuthar/awesome-gta-6 (license to be confirmed per file)

## Implementation requirements for Claude
1. Integrate this content with bundled library and remote SHA-256 manifest updates. Keep cached last-known-good data if network fetch fails.
2. Add a reusable Compose `ControllerSequence` renderer for all button_sequence cheat methods. Split comma-delimited tokens, trim and uppercase. UP/DOWN/LEFT/RIGHT map to visible **↑ ↓ ← →** icons; use padded rounded keys with consistent dimensions and content descriptions. Render other buttons using the console-specific labels (e.g. PlayStation △ ○ □ × L1 R1; Xbox Y B X A LB RB). Preserve button order; wrap after multiple glyphs on small phones; never cut sequences off. This is a visual guide, not an interactive game controller.
3. Above GTA VI sequence, render a console-specific activation strip: PS5 **D-pad ↑ → hold L1 + R1 → enter code**; Xbox **D-pad ↑ → hold LB + RB → enter code**. This strip is separate from the actual cheat sequence and should not be copied as part of the code.
4. On PC typed codes, render monospaced text, not controller glyphs. For GTA VI PC show an unavailable-platform explanation, not fake codes.
5. Show verification status and sources for every entry. Conflicting-source entries show a caution label, not confirmed badge.
6. Test 61 filtered GTA VI cards, all controller directions, copy, font scaling, scrolling/wrapping, screen readers, offline fresh install, update-now action, and navigation restore.
