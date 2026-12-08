# CheatCodes Hub — original artwork update (2026-12-08)

This update keeps **all 28 games, 549 cheats, and all existing game JSON untouched**, including GTA VI's 61 research records. It adds unique original themed illustrations for the 20 previously generic-artwork game entries, with `icon.webp` (256x256) and `cover.webp` (800x500) per game.

## Deployment

Extract into the **root** of `masheransari/CheatCodes-Hub` and commit all files together. Remote cover/icon URLs in `catalog.json` now point to matching GitHub Pages paths. The updated `manifest.json` and `catalog.json` share a new version and the manifest catalog hash was recalculated.

**Android limitation:** These assets are remotely hosted. An existing APK may display its generic fallback when offline until it has cached these images. To guarantee these 20 artworks on an airplane-mode **fresh install**, bundle them in the Android app in the next release. Do not mistake `localCoverAsset` references in remotely downloaded catalog as automatically bundled APK assets.

## Art rights

The illustrations were generated for this project, are not game screenshots, and contain no official characters or logos. Final visual rights/trademark review before commercial release remains required.

## Verification

`validate_content.py` and `validate_expansion.py` run against this updated package; they do not test app decoding or ad display.
