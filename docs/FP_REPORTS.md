# False-positive reports for `dinput8.dll`

## Current release: v1.1.4 (2026-12-21)

The v1.1.4 player build `e14a5b58…` is flagged by 4 of 67 engines on
VirusTotal:

- Avast and AVG (one engine family): `Win64:Evo-gen [Trj]`
- Avira: `TR/W64.Evo`
- WithSecure: `Trojan.TR/W64.Evo`

All four are generic heuristics on an unsigned DLL that patches its own
process. Every other engine in that report, including Bitdefender, ALYac,
Arcabit, Emsisoft, GData, VIPRE, Cynet and Microsoft Defender, reported
clean. Detection is not proof of malware or a false positive; only the
vendor can whitelist a hash.

## Previous build: v1.1.3 (reported 2026-11-02; Bitdefender confirmed 2026-11-04)

The v1.1.3 player build `2d1cdddc…` was flagged by 8 of ~75 engines:

- `Gen:Variant.Yogi.106039` — Bitdefender's engine, licensed by ALYac,
  Arcabit, Bitdefender, Emsisoft, GData, MicroWorld-eScan and VIPRE
  (7 of the 8 flags).
- `dll.unknown.yogi` — Cynet (CTX), a generic unsigned-DLL heuristic.

Bitdefender confirmed the false positive on 2026-11-04; Cynet's report is
still open. That confirmation covers the v1.1.3 hash. v1.1.4 is a new hash
and its current flags are different, so the earlier two submissions did not
cover the engines that flag v1.1.4. New reports are needed for Avast/AVG,
Avira and WithSecure.

Shared facts (attach to every report):

- File: `dinput8.dll`, 80,384 bytes, PE32+ x64 DLL, unsigned.
- SHA-256: `e14a5b58f1de1109854f14ef6d61c0845c4e8ae47c82edbd13724796f140d87e`
  (v1.1.4). Historical v1.1.3 hash:
  `2d1cdddce6134fefd019f18da62848fd969394aa35d6094c004ef4ab102655e5`.
- VirusTotal: https://www.virustotal.com/gui/file/e14a5b58f1de1109854f14ef6d61c0845c4e8ae47c82edbd13724796f140d87e
- Source: https://github.com/Kenja-mc/nioh4p (MIT license).
- What it is: an open-source DirectInput 8 proxy for *Nioh: Complete
  Edition* (Steam appid 485510). `nioh.exe` statically imports
  `dinput8.dll`, so the proxy loads before the game entry point and
  forwards every DirectInput export to the system DLL. It raises the
  game's own Steam/EOS lobby size from 2 to 4 inside the game process
  and writes a plain-text log. It has no network code, no persistence,
  no registry access and no injection into other processes; it gates
  every patch on the host executable's PE identity and exact code bytes,
  and is inert in any other process.

## Bitdefender (v1.1.3: covers ALYac, Arcabit, Bitdefender, Emsisoft, GData, MicroWorld-eScan, VIPRE)

Form: https://www.bitdefender.com/consumer/support/answer/29358
("Incorrect Detection: Report a False Positive"). Attach the DLL or paste
the SHA-256.

> False positive: `Gen:Variant.Yogi.106039` on an unsigned open-source game
> mod. `dinput8.dll` (SHA-256 2d1cdddc…55e5) is a DirectInput 8 proxy for
> Nioh: Complete Edition; it forwards all DirectInput exports to the system
> DLL and adjusts the game's own lobby size in the memory of its own
> process. No network, persistence or injection code. Inert in every process
> except nioh.exe. Full source: https://github.com/Kenja-mc/nioh4p. The same
> detection is shown by your engine licensees (ALYac, Arcabit, Emsisoft,
> GData, MicroWorld-eScan, VIPRE); please whitelist the hash engine-side so
> the fix reaches them.

Confirmed false positive (2026-11-04): Bitdefender replied that
`Gen:Variant.Yogi.106039` on this file is a false positive. The removal
reached the engine licensees; v1.1.4 is clean in Bitdefender, ALYac,
Arcabit, Emsisoft, GData and VIPRE on VirusTotal.

## Cynet (CTX): `dll.unknown.yogi`

Channel: Cynet support, via the contact page on cynet.com (community vendor list:
https://gist.github.com/skmedix/6cdce9d6d3b464c1bd719b72d1f6bce4).
Attach the DLL, the SHA-256 and the VirusTotal link.

> False positive: `dll.unknown.yogi` is a generic heuristic on an unsigned
> open-source game mod. `dinput8.dll` (SHA-256 2d1cdddc…55e5) is a
> DirectInput 8 proxy for Nioh that patches only its own process after
> verifying the host executable's identity. No network or persistence
> code. Source: https://github.com/Kenja-mc/nioh4p.

Cynet's v1.1.3 report is still open. Cynet reports v1.1.4 clean on
VirusTotal.

## Avast / AVG (v1.1.4): `Win64:Evo-gen [Trj]`

Report through the Avast false-positive form. Avast and AVG share one
engine, so one report covers both flags.

> False positive: `Win64:Evo-gen [Trj]` on an unsigned open-source game mod.
> `dinput8.dll` (SHA-256 e14a5b58…d87e) is a DirectInput 8 proxy for Nioh:
> Complete Edition. It forwards all DirectInput exports to the system DLL,
> adjusts the game's own lobby size in its own process, and has no network,
> persistence or injection code. Inert outside nioh.exe. Full source:
> https://github.com/Kenja-mc/nioh4p. Please whitelist the hash engine-side.

## Avira (v1.1.4): `TR/W64.Evo`

Report through Avira's false-positive form.

> False positive: `TR/W64.Evo` on an unsigned open-source game mod.
> `dinput8.dll` (SHA-256 e14a5b58…d87e) is a DirectInput 8 proxy for Nioh:
> Complete Edition. It forwards all DirectInput exports to the system DLL
> and adjusts the game's own lobby size in its own process. No network,
> persistence or injection code. Full source:
> https://github.com/Kenja-mc/nioh4p.

## WithSecure (v1.1.4): `Trojan.TR/W64.Evo`

Report through WithSecure's false-positive form.

> False positive: `Trojan.TR/W64.Evo` on an unsigned open-source game mod.
> `dinput8.dll` (SHA-256 e14a5b58…d87e) is a DirectInput 8 proxy for Nioh:
> Complete Edition. It forwards all DirectInput exports to the system DLL
> and adjusts the game's own lobby size in its own process. No network,
> persistence or injection code. Full source:
> https://github.com/Kenja-mc/nioh4p.

## Microsoft Defender: `Trojan:Win32/Wacatac.C!ml` (previous builds only)

Defender at defaults showed 0 detections on the Windows 11 VM test of
player build `48415ff0` (release zip, harness and `nioh.exe`). That VM test
covered `48415ff0`, not v1.1.3 or v1.1.4. Defender reports v1.1.4 clean on
VirusTotal. No report needed unless a future scan flags it.

## If Nexus Mods quarantines the file

Current status (2026-12-21): 1.1.4 main, source, assist-gauge, enemy-health
and kodama are quarantined; player, plugin, shrines and shrine-respawn are
cleared. The mod page shows `Some suspicious files`. Old versions are mostly
cleared, except main 1.1.3, plugin `1` and player `1`.

Email support@nexusmods.com with the mod page link
(https://www.nexusmods.com/nioh/mods/43), the VirusTotal link above and the
source repository. State that the detections are generic heuristics on an
unsigned open-source DLL, that the v1.1.4 flags are Avast/AVG, Avira and
WithSecure, and that the file will not be deleted. Do not delete or
re-upload the file while the review is open.
