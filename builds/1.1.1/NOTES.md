# Hockenheim 1.1.1 (30 Nov 2026): ERS fitted to Hockenheim; overtake triggers consistent

From 1.1.0, two changes answering the user's 1.1.0 race (30 Nov, `kmt_20261130_222957`) and their notes ("adjust the
ERS limits in deploy … to fit the characteristics of this track", "I also had Overtake mode from the get go"). AI
records, track, scenery and every other value are 1.1.0's.

## 1. Files

`hockenheim_1.1.1_PRIVATE.zip`: 1,918,051,879 bytes, 1,194 files, manifest at the zip root, **five parts**.

| file | bytes | sha256 |
|---|---|---|
| `hockenheim_1.1.1_PRIVATE.zip.part0` | 419,430,400 | `fe001851513527c25851c3ad727fdd0a6ad1ed4450b71a5989ddab603dc6cde8` |
| `hockenheim_1.1.1_PRIVATE.zip.part1` | 419,430,400 | `145eacee703ff1c9880485dd363461c4846f071069f9dd9349abb6141863bd49` |
| `hockenheim_1.1.1_PRIVATE.zip.part2` | 419,430,400 | `017ad5292946b14c1f6c5eed8741a646a525ce165e60d4f05e42b818d36d2fb6` |
| `hockenheim_1.1.1_PRIVATE.zip.part3` | 419,430,400 | `f2f27b33df99a111d7d6b04690358e6c1cf7b4431f2d649d04e7cb2670edfdc2` |
| `hockenheim_1.1.1_PRIVATE.zip.part4` | 240,330,279 | `123483912575d276db134ddba3e11ce824279cbde9895c8a8aed05915404d20c` |
| **zip (joined)** | 1,918,051,879 | `b91c6820c05ca04947afbaed633f26d02820da21dbcbff3328e02685e810b273` |
| `hockenheim.erp` inside | 556,527,267 | `8d719834b581303b7bf24389496ab048582943c9aad7dc45be5bc1ae0305a3e1` |

## 2. Join and check (Windows)

    copy /b hockenheim_1.1.1_PRIVATE.zip.part0 + hockenheim_1.1.1_PRIVATE.zip.part1 + hockenheim_1.1.1_PRIVATE.zip.part2 + hockenheim_1.1.1_PRIVATE.zip.part3 + hockenheim_1.1.1_PRIVATE.zip.part4 hockenheim_1.1.1_PRIVATE.zip
    certutil -hashfile hockenheim_1.1.1_PRIVATE.zip SHA256

## 3. The base

Pajko's 1.0.2 (`source/SOURCE.md`); 1.1.0 (`builds/1.1.0/NOTES.md`) is the build this one changes.

## 4. What the user's 1.1.0 race showed

- **AI:** all 22 finished; corner minima, AI median − the user: T1 +1, T2 −7, hairpin −1, T8 0, Sachs −3, Südkurve −1
  km/h; top speed +3 (1.0.2's race: −18, −4, −7, −10, −4, +5; +11). AI median best ÷ the user's 1.018 (Bahrain's stock
  benchmark ~1.02), the user in cockpit view. The AI pace stays inside EA's rules (gates below, unchanged).
- **ERS:** the user harvested 6.39-6.54 MJ a lap, pinned at 1.1.0's 6.495 MJ race cap, and the battery bottomed at
  0.14-0.53 MJ every lap.
- **Overtake mode from lap 1:** at 326-591 m on lap 1 in **both** races (1.0.2's detection was at 4,184 m), the DRS /
  override-allowed flag 0 throughout, and the AI used mode 3 most on lap 1 in both. The game's rule is global
  (`drs.drs_allowed_lap` RaceStart = 1 for every mode group), not a track file. Not changed; a stock-track control
  (lap 1 of a Bahrain race) would confirm EA behaves the same.

## 5. What changed and why

| | 1.1.0 | 1.1.1 | rule |
|---|---|---|---|
| ERS model calibration | none (ersaudit as fitted at KMT and Bahrain) | the user's Hockenheim laps: harvest x1.139 (1.0.2 race, cap never reached: game 18.28 MJ, model 16.05 over laps 2-4); deploy x1.019 (1.1.0 race) | measure in the game (Art. 2) |
| Net per lap, the user's driving (calibrated) | −0.32 MJ | +0.07 MJ | EA's 25 tracks: median +0.05 |
| Cap ÷ true harvest | 1.04 | 0.99 | EA 0.93 / 1.00 / 1.05 |
| Deploy per km | 1.49 | 1.39 | EA 1.02-1.60 |
| MediumDeployFactor = HotLapDeployFactor | 0.80 | **0.75** | fit (`ers_fit.py`) |
| MediumDerateFactor = HotLapDerateFactor | 0.30 | **0.20** | fit |
| HarvestTorqueFactor | 1.0 | **0.8** | fit |
| HarvestLimitMGUK (race) | 6.495 MJ | 6.495 MJ | the user's 1.42 MJ/km |
| HarvestLimitQualifyingMGUK | 6.0 MJ | **6.4 MJ** | the net-zero cap, calibrated |
| Markup `ers_over_det` / `ers_over_act` | 0.915 / 0.943 (Südkurve; disagreed with the handling values at T2) | **0.1891 / 0.2125** (T2, 22 m after the handling values 0.1843 / 0.2077, EA's Bahrain offset) | EA's own pair agrees (lesson 8) |

Hockenheim clips (full throttle over the derate speed) 27% of the lap, above EA's p90 (25%; Monza 34%, Jeddah 27%):
`data/build_1.1.1/stock_ers.json`.

## 6. Gates

| gate | result |
|---|---|
| pace_gate | PASS 64.87 / 75.37 s (unchanged); spike PASS 15.1 km/h |
| origin_test | PASS −5 m, IQR 5 |
| ea_audit | identical to 1.1.0 (overtake gain +18.8, pace +0.1%, braking ≤4.7%, packages at EA's ratios) |
| pkg_audit | PASS |
| erp-verify | rebuild identical, 14,003 resources; only `hockenheim_common.trackmarkup` differs from 1.1.0 |
| manifest | only the `ers` block differs from 1.1.0; Swofty ops identical |

## 7. What to test

1. A race (5+ laps, recorded, difficulty noted): the battery should no longer bottom out in medium mode; tell me if
   overtake use still drains it.
2. The HUD's overtake prompt: detection now after T2, activation into the Parabolika.
3. For the lap-1 question: one recorded race start at Bahrain (or any stock track), to compare.
