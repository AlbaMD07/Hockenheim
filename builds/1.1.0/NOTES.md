# Hockenheim 1.1.0 (30 Nov 2026): Pajko's 1.0.2 with EA's AI and EA's database rules

Swofty addon only, private. The track, scenery, collision, garages, AI line and markup are Pajko's 1.0.2 byte for
byte; only the AI data (10 resource types under `/ai/`) and the database values changed. The audit that chose every
fix is `docs/reviews/HOCKENHEIM_AUDIT.md`.

## 1. Files

`hockenheim_1.1.0_PRIVATE.zip`: 1,918,051,014 bytes, 1,194 files, manifest at the zip root, **five parts**.

| file | bytes | sha256 |
|---|---|---|
| `hockenheim_1.1.0_PRIVATE.zip.part0` | 419,430,400 | `23e605abdd3039dcc18894503fd623934135fa4c4280c86eeb95a8d65ed27efb` |
| `hockenheim_1.1.0_PRIVATE.zip.part1` | 419,430,400 | `5c5f8bc24d8527f986b63e808253ef5730c70758be89f8e585a133b1098cb9f1` |
| `hockenheim_1.1.0_PRIVATE.zip.part2` | 419,430,400 | `6f34523a3d918890cdc66e2ee6d54a7b6fed0a11d8e0c476639ffc422bdf61b9` |
| `hockenheim_1.1.0_PRIVATE.zip.part3` | 419,430,400 | `d3b5809e608f8cdc56f51347d6915e4ee5bce1b266b7f52c6df360f110573899` |
| `hockenheim_1.1.0_PRIVATE.zip.part4` | 240,329,414 | `b7b667763e006c4c86c75339dc3ed72684fe99f7a0ec5c533c9801bfa0ff0ba7` |
| **zip (joined)** | 1,918,051,014 | `c985a461ad4e12171b27e2e0586a63f7360220a77d80c0fcec08f6b9ecec35e5` |
| `hockenheim.erp` inside | 556,527,262 | `47aea8713c4b7f48d95c4470541192d74ea416c9ccca034b0389e233fda8debb` |

## 2. Join and check (Windows)

    copy /b hockenheim_1.1.0_PRIVATE.zip.part0 + hockenheim_1.1.0_PRIVATE.zip.part1 + hockenheim_1.1.0_PRIVATE.zip.part2 + hockenheim_1.1.0_PRIVATE.zip.part3 + hockenheim_1.1.0_PRIVATE.zip.part4 hockenheim_1.1.0_PRIVATE.zip
    certutil -hashfile hockenheim_1.1.0_PRIVATE.zip SHA256

## 3. The base

Pajko's `hockenheim.zip` 1.0.2 (the user's copy): zip sha256 `52f6d2b8…079f`, `hockenheim.erp` `8ed7ebc8…c4f5`
(`source/SOURCE.md`). Keep it until 1.1.0 is confirmed.

## 4. What changed and why

| | 1.0.2 | 1.1.0 | rule (lesson) |
|---|---|---|---|
| AI car model, 38 team folders | generated: McLaren 2026 tops 311.3 / 308.5 / 323.3 km/h | Bahrain's seven table types: 294.4 / 289.2 / 339.3 | KMT: EA's car before the line (L1) |
| Pace records | brake at 2.17x the car; corners up to 25-40 km/h under physics | re-timed on EA's car (KMT aicalib, three rounds, EA's braking by difficulty, grade -2.6..+1.9%) | Dubai 17, 47; Sepang |
| Overtake gain | +0.0 km/h | +18.8 (EA +9.5..+27, median 19.1) | ea_audit 1 |
| Braking by difficulty | 8-25% over EA | within 0.0-4.7% at every step | ea_audit 4 (≤5%) |
| Records origin | +12 m, IQR 42 | -5 m, IQR 5 | KMT/Dubai 16 (±10 m) |
| 2026 team gaps | Cadillac and five My Team cars all +1.73% | EA's (Brazil 0.59, Melbourne 0.41) | KMT teambalance |
| 2025 ÷ 2026, F2 ÷ 2026 | 1.005, 1.14-1.155 | 0.986-1.002, 1.095-1.113 (EA's medians) | ea_audit 7 |
| Generic car (fom_car) | corners up to 1.70x McLaren; 55 km/h spike | McLaren's records x EA's ratio for the same conditions (0.98-1.03) | Aragón 48; spike gate (L2) |
| Slider, `lb_min_time` | 80.17 → 71.24 s (not the records); lb inherited | 83.09 → 74.19 s from own records; lb 70.381; EA's 120.0 single entries | Dubai 67 |
| Laps | 64 / 21 / 40,40,40 | 67 / 22 / 27,38,0 (`f2` 38, 27, 27) | EA's distances (L3) |
| Fuel | Zandvoort-like (F1 2026 1.06 kg/lap) | Bahrain x full-throttle ratio 0.829 (1.09; F2 2.24) | kuwaitpkg.fuel |
| ERS | race 8.0 MJ, quali 7.5, deploy 0.7, derate 0.1 | race 6.495 (1.42 MJ/km), quali 6.0, deploy 0.8, derate 0.3, torque 1.0 | the user's rule; net zero |
| Override point | 0.915 / 0.943 (Südkurve) | 0.1843 / 0.2077 (T2 apex −3 m / +107 m, onto the Parabolika) | EA's rule |
| Swofty ops | f1_2025 laps/fuel only in the manifest; inherited fields set | every data set in both; inherited fields left to the parent (opcheck 0 manifest problems) | Dubai 75 (L4) |

## 5. Gates

| gate | result |
|---|---|
| pace_gate (reference `data/ai_pace_reference.json`, new) | PASS 64.87 / 75.37 s; spike PASS (largest step 15.1 km/h) |
| origin_test | PASS: line + route median −5 m, IQR 5 |
| ea_audit | 1 PASS +18.8; 2 PASS EA's tables; 3 PASS +0.1%; 4 PASS ≤4.7%; 5 WARN 0.66 (KMT method, as Aragón's 0.60; no symptom); 6 PASS; 7 PASS |
| AI level (ai_difficulty) | 100%: 1.103 (EA 1.101-1.130) PASS; easiest step 1.320 (EA 1.355-1.428) WARN, the records' shape |
| fom_gate (Aragón) | 2025 PASS; 2026 corners 0.98 PASS, one onset −25 m WARN: the gate compares medians over different record mixes; every fom record is its McLaren record x a constant (ratio spread along the lap 2e-4) |
| Cue (stock_cue, EA's band) | every braking corner inside it: T2 −24, hairpin −19, T8 −17, Sachs −31, Südkurve −18 (1.0.2: T2 +15, hairpin +22) |
| pkg_audit | PASS (0 foreign) |
| opcheck | 0 manifest problems; 284 ops on rows Swofty's track.add makes at activation (as 1.0.2) |
| erp-verify | rebuild identical, 14,003 resources, 0 md5 mismatches |
| Diff against 1.0.2 | the same 14,003 names; changed only AI types (AIAcceleration, AIBraking, AICornering, AICruising, AIThrottle, AIVPChar, ERSBoost, ERSUseGran, FuelBurnGran, VPTimes); nothing outside `/ai/` |
| Lint, renders | not run: no trackgen gamedata; scenery unchanged |

Reproduce: `tools/hockenheim/build_1.1.0.sh` (~12 min), then assemble and zip as above.

## 6. What to test

1. **Install:** remove or disable 1.0.2 in Swofty, install 1.1.0 (same id, same code).
2. **A race at difficulty 60, 5+ laps, recorded**, as your 30 Nov race: the AI should now be quicker through the
   slow corners (T2, hairpin, Sachs) and no longer gain 11 km/h on you on the straights. Tell me the difficulty.
3. **The braking cue**, braking at the start of red, recorded: T2, the hairpin, T8, Sachs, Südkurve. Early or late,
   and where.
4. **Career:** one weekend (practice to race) under the code `hockenheim`; back up saves first.
5. **My Team:** a pit stop from the 11th or 12th garage (the pit check found walls near garages 21-24's doors).
