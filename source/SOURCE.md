# The base: Pajko's Hockenheim for F1 25 (third-party; never in git)

| | |
|---|---|
| File | `hockenheim.zip` (the user's Drive, 30 Nov 2026) |
| Bytes | 1,844,202,559 |
| zip sha256 | `52f6d2b88e123f4c5df4067fa50b56887da4301b4083100b8541c0cd8119079f` |
| `hockenheim.erp` sha256 | `8ed7ebc8fd9123da725e9374a475576d835502a2f60ae4cbd4258cacf502c4f5` (482,692,712 bytes) |
| What it is | Swofty addon `pajko.hockenheim` 1.0.2 by Pajko: Codemasters' own F1 2019 Hockenheim (`hoc_*` assets, `.2019.mipmaps`) converted for F1 25. 1,185 mipmaps, 14,003 resources, 9 mode worlds, AI for the 2025, 2025 world, 2026, F2 2024-26 and safety-car packages |
| Swofty form | 1.5-style `track.add` (source `.`), track code `hockenheim` (a new code), `copy_slot` / `copy_from_track` `zandvoort` |

The art is EA's (Codemasters') and the conversion is Pajko's: every build made from it is private (`*_PRIVATE.zip`),
delivered to the user only. Only scripts, measurements and docs are committed.

# EA's files (the yardstick; never in git)

| | |
|---|---|
| File | `Dubai_game_files.zip` (the user's Drive, re-uploaded 30 Nov 2026) |
| Bytes | 881,848,171 (Dubai recorded 881,858,079 on 10 Nov: a re-zip) |
| sha256 | `9a4cf336e3a2e17d936ee45eda1e0a30873c1ca297ac6ec8e136c1307862ef5c` |
| Check | all 77 files in its `md5.txt` match; `ai_library/KMT_ai_library` (28 stock tracks + 3 reverse) and `KMT_team_laps.csv.gz` |

Unpacked into `game_files/` of a working copy of KMT's tools (`/home/user/work/kmt`), decoded per
Dubai-Autodrome `docs/BUILD.md` §1.3. `stockdb.json` = KMT `sepang/dbdump.py` on `gamedatabases.2025.bin`.

# The user's recording

`kmt_20261130_205408.kmtrec` (26,158,581 bytes, sha256 `565244f9…6bc7`): a 5-lap race on Pajko's 1.0.2, 22 cars,
the user in Verstappen's car, best 1:17.535.
