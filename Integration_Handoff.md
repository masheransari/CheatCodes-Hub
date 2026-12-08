# CheatCodes Hub integration handoff

The patch is based on commit `b21d8ee4a5d9b3ebf2a1b1db90085e28c66013ed`. All ten JSON files tracked by the deployed manifest matched the repository byte for byte. The archive contains replacement content and validation tools. There is no Android source or deployment change in this delivery.

## Content patch

1. Compare the target repository against the baseline commit. Merge any concurrent content edits to the catalog, sources and individual game files by stable ID before regenerating the manifest.
2. Apply `catalog.json`, `sources.json`, `images.json`, `games/` and `assets/games/` to a preview branch. Check existing artwork rights. New catalog records use two original generic fallback WebPs and null remote artwork URLs. Include the fallback in bundled Android assets or map it to the app’s existing generic image resource.
3. Use `manifest.json` as the publish entry point. If the final JSON bytes change, regenerate `manifest.files` with byte lengths and SHA-256 digests and use a new `dataVersion`. Publish manifests and their matching files from one commit.
4. Run `python validate_content.py` and `python validate_expansion.py` at the data root. In a preview app build, check initial bundled load, remote revalidation, a failed hash, offline reopen, catalog and game search, favorites keyed by preserved IDs, and the transition to GTA VI’s empty state.
5. Verify the loader maps new platform and edition IDs and renders `X` and `CROSS` as the PlayStation cross button on PlayStation only. Some preview payloads include optional fields: `verification.evidenceClass`, `warnings`, and input-specific `activationInstructions`, `playableEpisode` and `limitations`. If the app decoder rejects unknown fields, strip them from app-facing JSON and keep them in the editorial register. Rebuild hashes after adaptation.
6. Filter inputs by both platform and edition. PC Complete Edition includes episodes, so the existing `playableEpisode` detail needs to be retained when displaying an episode-only phone route. Where a cheat has several valid spellings, present the alternatives under the same effect card.
7. Keep `gta-vi-reports.json` out of the application manifest. Preserve favorites by ID, while replacing stale cached GTA VI content as soon as the manifest points at the empty game file. A preview should make the state clear without showing a verification badge.
8. Keep `command-templates.json` and `staged-inputs.json` outside the v1 manifest. A future app change can add typed parameter slots and contextual placeholders, controller button holds and a controller number, and menu navigation information. Template syntax needs argument validation or display-only behavior; the copy action should never imply a template is immediately executable.

## Compatibility groups

| Group | Content | Requirement |
|---|---|---|
| Existing input shapes | Five methods used by v1 | Use the existing card and source structure, with optional metadata decoding checked in the actual app. |
| Dynamic catalog additions | Twenty new game IDs | Confirm generic fallback, platform mappings and edition registration. |
| Structured command templates | Minecraft, RTS, Sims and developer consoles | App or schema change for argument rendering and safe copy behavior. |
| Structured controller holds | Bully Xbox 360 and original Xbox DOOM 3 | App or schema change for holds and second controller. |
| In-game toggles | Saints Row 2022 | Menu path label and clean/dirty warning support. |
| Unverified reports | GTA VI | Research-only archive, excluded from the app feed. |
