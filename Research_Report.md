# CheatCodes Hub expansion and verification report

**Research date** 8 December 2026

## 1. Executive summary

The review package contains **28 catalog games**, with **20 new games**, **488 logical effects**, and **999 input records** mapped to **1692 platform assignments**. It also contains 34 parameterized templates and 10 staged records. All 61 previously published GTA VI records are preserved in a separate evidence file and excluded from the app feed.

The baseline was the deployed GitHub Pages content. I fetched its manifest, catalog, sources, and all eight game files. All ten manifest-listed files matched the remote digests and the source checkout at b21d8ee4a5d9b3ebf2a1b1db90085e28c66013ed. The initial 138 rows included 61 GTA VI research reports. Across the other seven existing games, this package grows the effect count from 77 to 270.

| Evidence class in app-facing data | Effects |
|---|---:|
| Legacy unclassified not device tested | 76 |
| Single source reported | 319 |
| Conflicting reports | 2 |
| Officially documented | 91 |
| Independently corroborated under a documented independent-reproduction standard | 0 |
| Device tested during this project | 0 |

Exact input agreement across guides was used as supporting evidence. Editorial repetition, supplied screenshots without a visible input/result, and rows inherited from the baseline were insufficient to establish independent reproduction. The JSON evidence register marks the scope of each claim.

## 2. Existing-game expansion

| Game | Baseline | Current effects | Net change | Input records |
|---|---:|---:|---:|---:|
| Grand Theft Auto III | 8 | 22 | +14 | 49 |
| Grand Theft Auto: Vice City | 8 | 51 | +43 | 71 |
| Grand Theft Auto: San Andreas | 11 | 84 | +73 | 378 |
| Grand Theft Auto IV | 7 | 31 | +24 | 62 |
| Grand Theft Auto V | 36 | 36 | +0 | 133 |
| Grand Theft Auto VI | 61 | 0 | -61 | 0 |
| Red Dead Redemption 2 | 4 | 37 | +33 | 37 |
| Minecraft | 3 | 9 | +6 | 12 |

- **GTA III, Vice City and San Andreas.** The first two primarily gain Windows codes separated by the classic and Definitive builds. San Andreas also gains selected PlayStation and Switch mappings. All three remastered games gain selected Xbox One and Xbox Series inputs from explicit controller tables. A malformed console transcription for the floating-cars code is omitted. The coverage report surfaces remaining console and mobile gaps. [PC Gamer GTA III](https://www.pcgamer.com/gta-3-cheats-pc/) · [Vandal Vice City](https://vandal.elespanol.com/en/grand-theft-auto-vice-city/grand-theft-auto-vice-city-pc-cheats.html) · [PC Gamer San Andreas](https://www.pcgamer.com/games/grand-theft-auto/san-andreas-cheats/) · [Vandal Definitive Edition Xbox](https://vandal.elespanol.com/en/grand-theft-auto-san-andreas/gta-the-trilogy-cheats-xbox-series-x-s-one-all-cheat-codes.html)
- **GTA IV.** The data includes 16 base effects, six Lost and Damned effects and nine Ballad of Gay Tony effects. PC Complete Edition entries carry the playable episode for episode-exclusive inputs. An existing health/weapon label was narrowed to the shared health-and-ammunition effect because guides vary on additional effects. [SixStarsWanted](https://sixstarswanted.com/gta4-cheats.html) · [Six Star Games](https://sixstargames.com/gta-4/cheats/)
- **GTA V.** The 36 effects and 133 baseline activation strings match the GamesRadar+ tables after normalizing PlayStation cross notation and dialing punctuation. That comparison verifies the modern guide strings. Legacy controller scope remains inherited. PS3/Xbox 360 phone routes are excluded. Dodo, Kraken and Duke O’Death have progression warnings. [GamesRadar+ GTA V](https://www.gamesradar.com/gta-5-cheats/) · [PowerPyx GTA V](https://www.powerpyx.com/gta-v-all-cheats-list/)
- **RDR2.** The full 37-phrase guide set includes capitalization and punctuation notes, newspaper requirements and save limitations. The two weapon phrases with disputed newspaper requirements are flagged. The exact PC key and some paper thresholds remain open. [GamesRadar+ RDR2](https://www.gamesradar.com/red-dead-redemption-2-cheats/) · [MGame guide](https://rdr2.mgame.gg/guides/cheats)
- **Minecraft.** The game file stores executable presets, with parameterized commands in a separate version-aware register for Java and Bedrock. Each template lists its edition, permissions and argument guidance. Bedrock cheats affect achievements and Java uses a separate permission and advancement system. [Microsoft Learn commands](https://learn.microsoft.com/en-us/minecraft/creator/reference/content/commandsreference/examples/commandlist) · [Mojang commands](https://www.minecraft.net/en-us/article/minecraft-commands)

## 3. New games ranked for integration

The first group has publisher-backed input documentation and uses existing input types. The remainder are ordered by available coverage, platform usefulness and remaining validation effort.

| Priority | Games | Integration evidence |
|---|---|---|
| 1 | The Sims 4, Age of Empires II DE, Age of Mythology: Retold, Warcraft III, StarCraft, The Sims 2 Legacy | Publisher documentation. Windows is the main covered platform; Sims 4 includes Mac, PS4 and Xbox One. |
| 2 | Red Dead Redemption, Undead Nightmare, Liberty City Stories, Vice City Stories, Chinatown Wars | Good candidate breadth for story phrases, controller inputs and mobile replay-board input. Several ports remain open. |
| 3 | DOOM, DOOM II, DOOM 3, Skyrim, Fallout 4, The Sims 3 | Usable original PC coverage. Console re-releases and modern variations need separate research. |
| 4 | Saints Row 2, The Third and IV | Initial guide-backed coverage. Original and remastered scopes need expansion. |
| Staged | Bully: Scholarship Edition, Saints Row (2022) | Hold-and-press and native menu toggles need richer display. |
| Existing IDs | GTA Trilogy Definitive Edition, Minecraft Java and Bedrock | Edition-specific routes belong under the existing game IDs. |

[EA Sims cheats](https://www.ea.com/games/the-sims/the-sims-4/faq/cheats) · [Age of Empires support](https://support.ageofempires.com/hc/en-us/articles/24726304415892-Cheat-codes-for-Age-of-Empires-II-Definitive-Edition) · [Age of Mythology support](https://support.ageofempires.com/hc/en-us/articles/26890202488300-Cheats-for-Age-of-Mythology-Retold) · [Blizzard Warcraft III](https://classic.battle.net/war3/cheatcodes.shtml) · [Blizzard StarCraft](https://classic.battle.net/scc/pcheat.html) · [Plaion Boot Hill update](https://playersupport.plaion.com/en/support/solutions/articles/10000010357-boot-hill-update)

## 4. Platform compatibility matrix

Availability is scoped to the selected edition. See the downloadable matrix for route counts and the separate gap report for other ports and edition exceptions. The symbols below show input availability from the reviewed package.

| Game | Windows | PlayStation | Xbox | Nintendo | Mobile | Mac/Linux |
|---|---|---|---|---|---|---|
| GTA III / Vice City | Classic and DE codes | PS2 codes; modern availability | One/Series DE inputs | DE available | Ports available | Legacy platform coverage open |
| GTA San Andreas | Classic and DE codes | PS2, PS4 and PS5 inputs | One/Series DE inputs; legacy open | Switch DE inputs | Ports available | Legacy coverage open |
| GTA IV | Phone inputs | PS3 phone | Xbox 360 phone | No reviewed edition | No reviewed edition | No reviewed edition |
| GTA V | Typed/phone | PS3 buttons; PS4/5 buttons and phone | 360 buttons; One/Series buttons and phone | No reviewed edition | No reviewed edition | No reviewed edition |
| GTA VI | No release identified | PS5 reports held | Series X/S reports held | No released edition identified | No released edition identified | No released edition identified |
| RDR2 | Story phrases | PS4 phrases | Xbox One phrases | No reviewed edition | No reviewed edition | No reviewed edition |
| Minecraft | Java and Bedrock | PS4 Bedrock | One and Series Bedrock | Switch Bedrock | Android/iOS Bedrock | Java concrete commands and templates |
| Sims 4 | Official commands | PS4 commands | Xbox One commands | No reviewed edition | Separate products | Mac commands |
| DOOM titles | DOS/Windows codes | Port coverage open | DOOM 3 Xbox hold staged | Port coverage open | Port coverage open | Port coverage open |

## 5. Input-method inventory

| Method | Records |
|---|---:|
| Typed code | 379 |
| Button sequence | 394 |
| Phone number | 106 |
| Phrase | 78 |
| Command | 42 |

The route count treats a code shared unchanged across platforms as one input record. The platform assignment count expands the platform array. Repeated buttons retain their order. The staged records represent five phone toggles and five held-button sequences. Required parameters and optional arguments are represented explicitly in templates. Aliases remain grouped under the same effect.

## 6. GTA VI verification

Rockstar Games and Take-Two give **19 November 2026** as the console release date and list **PS5 and Xbox Series X/S**. The official launch material reviewed does not describe the cheat interface or establish a Windows release. [Rockstar Games](https://www.rockstargames.com/VI) · [Take-Two launch release](https://taketwointeractivesoftwareinc.gcs-web.com/node/32696/pdf#page=1)

GamesRadar+ displays the same directional sequence as the existing data for all 61 records. PowerPyx matches 58 as printed, with malformed direction tokens in Raise Wanted Level, Hauners Rhino Tank and Maibatsu Sanchez. PC Gamer provides partial support for the reported interface and shows unresolved entries in its code table. Its $250,000 sequence agrees with GamesRadar+ and PowerPyx, while its unlock cell is unspecified. The guides differ on whether both shoulder buttons are held together or the right button is pressed while the left is held. One published guide is dated a day before the official launch; that date alone establishes neither authenticity nor fabrication. [GamesRadar+ GTA VI](https://www.gamesradar.com/games/grand-theft-auto/gta-6-cheats/) · [PowerPyx GTA VI](https://www.powerpyx.com/gta-6-all-cheats) · [PC Gamer GTA VI](https://www.pcgamer.com/games/grand-theft-auto/gta-6-cheats-list/)

The evidence supports reporting that the codes circulate in post-release guides. The audit did not establish independent, versioned device reproduction or publisher confirmation for any code. There is no basis here to call all 61 fabricated or copied from GTA V. The archive preserves each sequence, original ID, unlock wording and source relationships. The catalog retains GTA VI with zero active entries pending a reproducible input and result.

## 7. JSON deliverables

The archive contains the 28 game files, v1 catalog, manifest, source registry, artwork inventory, coverage JSON, platform matrix, per-game metadata, input evidence register, command templates, staged inputs and GTA VI archive. The working data and reports are in separate files. The manifest only references the catalog, source registry and game data. The original validator and the expanded validator are included.

## 8. Validation and unresolved gaps

Both validators passed. The checks cover manifest paths and bytes, SHA-256, duplicate effect IDs and exact scoped inputs, known platform and edition IDs, catalog totals, asset paths, source links by ID, evidence completeness for packaged routes and the separate GTA VI data. The GTA V comparison matched each of the 133 values. The test scope was static content; no Android parser/device session or game reproduction was available. The per-game gap file identifies remaining edition, version, input and test work.

## 9. Commercial reuse and licensing

US Copyright Office guidance distinguishes facts, methods and systems from original expression and original database selection or arrangement. Exact factual commands and button inputs can be recorded without adopting a guide’s prose or arrangement. Game artwork, logos, screenshots, guide writing and original compilations need separate rights review. Trademark use should identify the applicable game while avoiding implied sponsorship. EU database law can restrict extraction or reuse of a substantial part of a qualifying database and may cover repeated systematic extraction. Review website terms, API terms, and licenses before systematic collection or commercial redistribution. Attribution identifies the evidence and does not grant a license. Two original generic illustrations serve as fallbacks for new games; existing art remains subject to the repository’s rights review. [U.S. Copyright Office](https://www.copyright.gov/help/faq/faq-protect.html) · [U.S. Copyright Office databases](https://www.copyright.gov/register/tx-databases.html) · [EU database directive summary](https://eur-lex.europa.eu/EN/legal-content/summary/legal-protection-databases.html)

## 10. Integration

Apply the candidate in a preview branch. Validate bytes after all edits, publish the manifest and its referenced content from one commit, and confirm the Android decoder accepts the added game and edition records. Keep the current cache-first and last-known-good behavior. Test the bundled and remote paths, platform filtering, empty GTA VI state and the catalog fallback illustration. Instructions, optional metadata fields and verification steps are in the integration handoff.
