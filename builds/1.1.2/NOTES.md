# Hockenheim 1.1.2 (1 Dec 2026): the overtake point back at the end of the lap; ERS from EA's nearest tracks

From 1.1.1, answering the user's 1.1.1 race at difficulty 60 (`kmt_20261201_105303`): "the AI is either still way too
quick for 60 or the ERS is still not optimised", and overtake mode on lap 1 "a couple of corners" in.

## 1. Files

`hockenheim_1.1.2_PRIVATE.zip`: 1,918,052,167 bytes, 1,194 files, manifest at the zip root, **five parts**.

| file | bytes | sha256 |
|---|---|---|
| `hockenheim_1.1.2_PRIVATE.zip.part0` | 419,430,400 | `dd566ff71a4be001f18212bed82de06a702c6858754483c02bfe32d0aa6c8942` |
| `hockenheim_1.1.2_PRIVATE.zip.part1` | 419,430,400 | `c1320181d4bd12ff8a87323dd6eb020af7a1b8e62b46a3abcf81c15cde29df3c` |
| `hockenheim_1.1.2_PRIVATE.zip.part2` | 419,430,400 | `353fa388e95ef60b0edfce030628586db8b5784e2b401d3f25b8d417ee2c4ce7` |
| `hockenheim_1.1.2_PRIVATE.zip.part3` | 419,430,400 | `b217a9af9eb401f431cc4de813f5946c959d6197b41b8bf97ab455b7b20ad663` |
| `hockenheim_1.1.2_PRIVATE.zip.part4` | 240,330,567 | `e876a9d4696a2e3b8fa36e29bc84da9ff861d20df7347a349b16456fc4fd80a9` |
| **zip (joined)** | 1,918,052,167 | `da70838204985851084d6003fc1a80de97d6065f31b075cb60ecc9826ebdecf7` |
| `hockenheim.erp` inside | 556,527,286 | `83510913e1589361c1e2b90666eee54d18f417c9aafa7950a365504e7c44430f` |

## 2. Join and check (Windows)

    copy /b hockenheim_1.1.2_PRIVATE.zip.part0 + hockenheim_1.1.2_PRIVATE.zip.part1 + hockenheim_1.1.2_PRIVATE.zip.part2 + hockenheim_1.1.2_PRIVATE.zip.part3 + hockenheim_1.1.2_PRIVATE.zip.part4 hockenheim_1.1.2_PRIVATE.zip
    certutil -hashfile hockenheim_1.1.2_PRIVATE.zip SHA256

## 3. What the 1.1.1 race showed

- **Lap time:** the AI was slower: median best 1.039 of the user's 77.04 s, fastest 1.017. Slower at every corner (−6 to
  −16 km/h) but 9 km/h faster at the top (320 / 311).
- **Where:** the Parabolika. At 1,000 m the fastest AI had a full battery (4.00 MJ) and ran most of the straight in
  overtake mode, still deploying 110-135 kW to 334 km/h; the user (2.13 MJ, medium mode) was at 0 kW and held at 311
  km/h from 1,508 m (the derate). 1.1.0 had moved the overtake point to T2, so its activation zone fed straight onto
  the Parabolika: every AI car within a second of another got its boost on the track's longest straight, every lap.
- **Energy, laps 2-4:** the user harvested 5.75-5.90 MJ (under the cap), deployed 5.76-6.25 MJ, battery low 0.24-0.72;
  the AI harvested 6.58-6.78 (the cap plus overtake mode's 0.5 MJ bonus). 1.1.1's fit had predicted 6.43 MJ and
  +0.07 MJ net for the user: it failed its prediction.
- **Overtake mode on lap 1:** the user in mode 3 at 322-327 m on lap 1 and the AI from the grid (−176 m), in all three
  races, whether the detection point was at 4,184 m (1.0.2) or 843 m (1.1.0, 1.1.1). It does not follow the track's
  overtake point. The markup's `first_corner` zone ends at 366 m here (Bahrain 915 m), the game's lap rule is global
  (`drs.drs_allowed_lap` RaceStart 1), and the status packet's DRS flag is 0 all race. NEEDS USER: one race start at a
  stock track (Bahrain), recorded, to see whether EA's tracks do the same.

## 4. What changed and why

| | 1.1.1 | 1.1.2 | rule |
|---|---|---|---|
| Overtake detection / activation (manifest) | 0.1843 / 0.2077 (T2) | **0.9051 / 0.9285** (Südkurve apex 4,142 m −3 m / +107 m) | EA's points are all at the lap's end: Bahrain 0.905, Losail 0.917, Silverstone 0.942 (its longest straight is mid-lap) (lesson 10) |
| Markup `ers_over_det` / `ers_over_act` | 0.1891 / 0.2125 | **0.9099 / 0.9333** (22 m after, Bahrain's offset) | lesson 8 |
| Deploy (medium, hot lap) | 0.75 | 0.75 | EA's three nearest tracks by energy, 1/distance-weighted: Austria 0.92 (0.7 / 0.3 / 0.8), Mexico 1.42 (0.8 / 0.25 / 0.8), Abu Dhabi 1.44 (0.8 / 0.2 / 0.95) |
| Derate | 0.20 | **0.25** | same |
| Harvest torque | 0.80 | **0.85** | same |
| Race / qualifying cap | 6.495 / 6.4 MJ | 6.495 / 6.4 MJ | the user's 1.42 MJ/km; qualifying unchanged |

The AI records, track, scenery and every other value are 1.1.0's (ea_audit identical).

## 5. Gates

pace_gate PASS (64.87 / 75.37 s), spike PASS (15.1 km/h); origin_test −5 m (IQR 5); ea_audit identical to 1.1.0;
pkg_audit PASS; erp-verify rebuild identical (only `hockenheim_common.trackmarkup` differs from 1.1.1); the manifest
differs from 1.1.1 only in `ers`.

## 6. Predictions (what the next race should show)

- On the Parabolika the AI no longer in overtake mode as a pack: its top there within a few km/h of the user's; its
  overtake use moves to the main straight (Südkurve onto the line), from the end of lap 1.
- The user's harvest a little higher (derate and torque up): about +0.2-0.3 MJ a lap.
- If overtake mode still appears just after T1 on lap 1, it is not the track's point (it did so with Pajko's point
  too); a Bahrain race start will tell whether EA's tracks do the same.
