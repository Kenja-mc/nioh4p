# Nexus Mods upload kit

Everything needed to publish the player build on `nexusmods.com/nioh`.
Fill each `<…>` placeholder before publishing.

## 0. What is verified

| Item | Status |
|---|---|
| Four players in one Torii Gate mission on the test rig (four local clients) | Yes - both formations stable, three companion bars on every screen |
| Harness (player and research mode, filter-drop path, ownership, enemy-health) | Pass |
| Host name gates, unsupported-build switch-off, preflight line | Pass |
| Saves untouched by install and removal | Yes - checksums before and after are identical |
| Real Windows | Windows 11 VM: player build `48415ff0` (predecessor, not 1.1.3 or 1.1.4) loaded in the harness and `nioh.exe` with Defender at defaults and Smart App Control on, 0 detections; no gameplay. 1.1.4 has no VM test; VirusTotal shows Microsoft Defender clean |
| Nexus 1.1.4 file scan | main, source, assist-gauge, enemy-health and kodama quarantined; player, plugin, shrines and shrine-respawn cleared; page shows `Some suspicious files` |
| Play over the internet with real Steam accounts | No |
| Mission completion, deaths, revives, rewards | No |
| The add-ons' behavior in a live fight | No - load and settings publication are verified |

## 1. Page metadata

- Game: Nioh (Complete Edition), Nexus game id `nioh`
- Mod name: `Four Player Co-op (Torii Gate)`
- Version: `1.1.4` - matches the VERSIONINFO inside `dinput8.dll`
- Category: Gameplay
- Tags: live `Utilities for Players` only; add the `AI Assisted` disclosure tag
  (see §2).
- Summary (<= 200 chars): `Play Nioh missions with up to four players through the Torii Gate. Raises the game's own lobby size, adds the fourth player's health bar (a plain gauge for now), and comes with optional add-ons.`
- Requirements: Nioh: Complete Edition (Steam), the same game build on every
  PC. Windows 10 or 11, or Linux / Steam Deck with Proton. Every player
  installs the mod.
- Permissions (owner-approved target): third-party assets = none; no
  donation points; no re-uploads; no monetization; no paid mod packs; keep
  Ask Me for AI training/modification and forks. The live page still shows:
  third-party assets unspecified, donation points allowed for mods using
  assets, modification/asset-use/AI/forks = Ask Me, upload/conversion/sold
  mods = no. Apply the target in the Permissions editor.
- Live page (published): https://www.nexusmods.com/nioh/mods/43 - version
  1.1.4, nine file entries (main `All-in-one (core and add-ons)` plus eight
  optionals; 1.1.3 versions are archived as old versions), category Gameplay,
  tags `Utilities for Players` only, description BBCode pasted. File scan
  status: main, source, assist-gauge, enemy-health and kodama 1.1.4
  quarantined; player, plugin, shrines and shrine-respawn 1.1.4 cleared;
  page shows `Some suspicious files`. Gallery: 3 images; image 228 (primary)
  is the old in-mission crop, 229 is `four-players.png`, 230 is `hud-bars.png`.
- License: MIT (`LICENSE`). File credits: none (owner choice). Source and
  test notes: https://github.com/Kenja-mc/nioh4p

## 2. Description (paste as BBCode)

```bbcode
[size=5]Play Nioh with up to four players[/size]
Nioh's co-op is a host plus one visitor. This mod raises the game's own lobby
to four and adds the fourth player's health bar (a plain gauge for now), so
two, three or four players can take one mission through the Torii Gate
("Yokai Realm with a Companion"). Every player installs the mod; no game
files are modified.

[size=4]Install[/size]
[list=1]
[*]Close the game.
[*]In Steam: right-click Nioh, choose Manage, then Browse local files.
[*]Extract [font=Courier New]nioh4p-all.zip[/font] into that folder. It carries everything.
[*]If another mod already provides [font=Courier New]dinput8.dll[/font], use the plugin route in the included README instead of overwriting it.
[*]Start the game from Steam on every PC.
[/list]
Linux / Steam Deck: if the mod does not load, set the Steam launch option
[font=Courier New]WINEDLLOVERRIDES="dinput8=n,b" %command%[/font].

[size=4]Play[/size]
[list]
[*]Everyone: Torii Gate, Yokai Realm with a Companion, Without Conditions, Secret Word off.
[*]Host searches first; visitors search before the preparation countdown ends.
[/list]

[size=4]Check that it loaded[/size]
The log's first lines contain [font=Courier New]preflight: exe=ok[/font].
If it says [font=Courier New]exe=unsupported[/font], your game build differs -
update the game on every PC.

[size=4]Optional add-ons[/size]
Five optional changes ship in the all-in-one zip, each with its own settings
file in [font=Courier New]DLLMods[/font]: shrine reuse, visitor Kodama,
enemy-health scaling, assist-gauge drain and shrine respawn. Turn one off
with [font=Courier New]enabled=0[/font]; delete its DLL to remove it. Their
behavior in a live fight is still under test.

[size=4]Antivirus[/size]
The DLL is unsigned and patches game memory inside the game's own process,
so some scanners flag it generically (currently 4 of 67 engines: Avast/AVG,
Avira and WithSecure, all heuristics). VirusTotal: https://www.virustotal.com/gui/file/e14a5b58f1de1109854f14ef6d61c0845c4e8ae47c82edbd13724796f140d87e. If yours blocks it, keep protection on and
report the detection - or delete the mod files and the game is stock again.

[size=4]AI disclosure: AI Assisted[/size]
Developer-led mod. AI coding assistants were used for code review, test
tooling, build scripts, documentation edits and refactoring suggestions; the
author reviewed and tested every change. AI-assisted outputs in the
repository include parts of the source code, build scripts, tools and
documentation. Development history: git commits and test-rig notes at
https://github.com/Kenja-mc/nioh4p. Models used in project coding sessions
include opencode-go/deepseek-v4.1-flash, openai-codex/gpt-6-luna,
anthropic/claude-opus-5-5, anthropic/claude-sonnet-5-5,
anthropic/claude-haiku-5-5, zai/glm-5.3,
openrouter/dots-studio/dots-3-note-preview:free and
novita-free/apodex/apodex-1.1-mini. No AI-generated textures, voices, music
or in-game images are included; screenshots are real game captures.

[size=4]Limits[/size]
[list]
[*]The fourth health bar is a plain gauge: no name, and its fill does not track its own companion.
[*]The in-mission status card still shows only one companion.
[*]Internet play with four Steam accounts, mission completion and revives are unproven.
[/list]

[size=4]Uninstall[/size]
Delete [font=Courier New]dinput8.dll[/font], [font=Courier New]nioh3p.ini[/font],
[font=Courier New]DLLMods\nioh4p*[/font] and [font=Courier New]nioh3p*.log[/font].
Keep your save backup: modded play can save game changes, for example
collected Kodama.

[size=2]Not affiliated with or endorsed by Koei Tecmo or Team Ninja.[/size]
```

## 3. Files tab

- Main file: `nioh4p-all.zip` (version `1.1.4`, category Main). One zip, no
  nested archives.
- Optional files: `nioh4p-player.zip` (core only) and the five
  `nioh4p-<addon>.zip` per-piece add-ons, for players who do not want the
  whole set. `nioh4p-plugin.zip` for external-loader setups.
- An optional `nioh4p-1.1.4-source.zip` with `src/`, `build.sh`,
  `tools/pechecksum.py` and `tools/importcheck.py` helps vendor reviews and
  users.
- Nexus v3 API ids: mod UID `11832634900523`; API file ids `8298069` all-in-one,
  `8298090` player, `8298102` plugin, `8298108` shrines, `8298111` kodama,
  `8298126` enemy-health, `8298129` assist-gauge, `8298132` shrine-respawn,
  `8298135` source.
- Scan status on 2026-12-21: 1.1.4 main, source, assist-gauge, enemy-health
  and kodama are quarantined; player, plugin, shrines and shrine-respawn are
  cleared. Old versions are mostly cleared, except main 1.1.3, plugin `1`
  and player `1` are quarantined. The page shows `Some suspicious files`.
  Do not delete or re-upload; email `support@nexusmods.com` with the page,
  the VirusTotal link and the source repository.
- Do not include dumps, logs or test tools.

## 4. Images

Local gallery files:

1. `docs/img/four-players.png` - four characters together in a mission with
   three companion bars (1280x720). Should be the page thumbnail/primary
   image.
2. `docs/img/hud-bars.png` - HUD crop showing all three companion bars
   (799x468).
3. `docs/img/preparation-roster.png` - the actual four-player preparation
   screen (`frame68-initial-prep-a.png`, 1280x720) showing the host plus
   three companions before the countdown.

The live Nexus gallery has three images and is wrong: image 228 (currently
primary) is the old in-mission crop with three companion names, image 229 is
`four-players.png`, image 230 is `hud-bars.png`. Replace image 228 with the
new `preparation-roster.png`, set image 229 as primary, and keep 230. The
visitor-search and log-line images in earlier notes were not uploaded.

## 5. Pre-publish checklist

- [x] Freeze the release hash: core `dinput8.dll` SHA-256
      `e14a5b58f1de1109854f14ef6d61c0845c4e8ae47c82edbd13724796f140d87e`.
- [x] Scan that DLL on VirusTotal and put the link in the description. The
      `virustotal-scan` workflow reports 4/67 heuristic flags for the core
      DLL; its run summary carries the report links.
- [ ] Follow up vendor reports and keep ticket numbers. Bitdefender confirmed
      the v1.1.3 false positive on 2026-11-04; Cynet is still open. The v1.1.4
      flags are Avast/AVG, Avira and WithSecure, so new reports are needed.
      Drafts and current evidence are in `docs/FP_REPORTS.md`.
- [ ] Ask one Windows friend to install the mod and send their `preflight:`
      line.
- [x] Owner decisions recorded: intended permissions (third-party assets =
      none, no donation points, no re-uploads, no monetization), file credits
      none, AI disclosure = AI Assisted, license = MIT.
- [ ] Apply the owner-approved permissions and add the `AI Assisted` tag in
      the Nexus editor. Live permissions still show third-party unspecified
      and donation points allowed.
- [x] Update the description: VirusTotal link/count and AI Assisted
      disclosure.
- [ ] Replace gallery image 228 with `docs/img/preparation-roster.png` and
      set image 229 as primary.
- [x] Add "not affiliated with Koei Tecmo or Team Ninja" to the page
      (BBCode footer) and to both READMEs.
- [ ] Email `support@nexusmods.com` about the quarantined 1.1.4 files (main,
      source, assist-gauge, enemy-health, kodama) with the mod page link, the
      VirusTotal link and the source repository. Do not delete or re-upload.

## 6. Versioning

Bump the DLL version (`src/proxy/nioh3p.rc`) with every release that changes a
binary, and keep it equal to the Nexus page version. A rebuild makes a new
hash and a new Nexus file entry; old files stay up for the users who have
them.

## 7. Automation (GitHub Actions)

Four workflows sit next to `ci.yml` in `.github/workflows/`.

- `virustotal-scan` — fires on every release publish, or is dispatched with a
  tag: scans each release zip and the DLLs inside them through the free
  public API and posts a verdict table with report links to the run summary.
  Without the `VT_API_KEY` secret it warns and does nothing. The v1.1.4 run
  reports 4/67 heuristic flags for the core DLL and 6/68 for the all-in-one
  zip.
- `nexusmods-upload` — manual only; `NEXUS_UPLOADS_ENABLED` is `true` and the
  `NEXUS_API_KEY` secret is set. It downloads one release asset, prints its
  SHA-256, and adds it as a new version of an existing file entry (`file_id`
  input; optional description, changelog, category and page-version bump).
  The v3 upload API is beta and cannot create file entries, so first uploads
  stay on the web UI (§1, §6); use the workflow for re-uploads and version
  bumps of the existing entries. The v3 endpoints take the API file id and
  the unique mod id (`11832634900523`), not the legacy per-game ids from the
  page URL. All nine 1.1.4 entries were uploaded through this workflow on
  2026-12-21.
- `nexusmods-files` — manual only; validates `NEXUS_API_KEY` and prints the
  file entries on mod 43: legacy v1 ids/versions, v3 API file ids, each
  version's `security_scan_status` and primary flag, and related v1 metadata.
- `nexusmods-description` — manual only; patches the mod 43 description from
  a full BBCode string input and verifies the stored result.
