# Hockenheim (Pajko 1.0.2): audit by the constitution (Part III)

Audited on 30 Nov 2026: Pajko's Swofty addon `pajko.hockenheim` 1.0.2 as the user installed it (`hockenheim.erp` sha256
`8ed7ebc8…`, `source/SOURCE.md`), and the user's 5-lap race on it (`kmt_20261130_205408.kmtrec`). The method is
Dubai-Autodrome's `docs/CONSTITUTION.md` Part III; every figure is judged against EA's stock tracks: KMT's 28-track AI
library, Bahrain's full archives and the user's `gamedatabases.2025.bin` (`Dubai_game_files.zip`, re-uploaded 30 Nov,
all 77 md5s checked). Dubai's and KMT's tools ran unchanged, from a working copy (Article 12). Raw outputs are private
(`/home/user/work/aud`). **This table was written before any change shipped.**

Verdicts: **PASS** inside EA's range or the pass mark; **WARN** inside, at an edge, or explained; **FAIL** outside EA's
range or against a written rule; **NEEDS USER** a drive or verdict is needed.

## What the track is

Codemasters' own F1 2019 Hockenheim (`hoc_*` models and textures), converted to F1 25 by Pajko: 14,003 resources, nine
mode worlds (`f1`, `f1_26`, `f1_myteam`, `f1_26_myteam`, `f1_previous_myteam`, `f1_story`, `f2`, `f2_26`, common), the
F1 2019 AI line and track-space, and AI for the 2025, 2025 world, 2026, F2 2024-26 and safety-car packages. The
geometry, scenery, garages and line are EA's own work; the weak part is the AI data and the database values the
conversion had to make.

## 1. Identity and safety

| Check | Hockenheim 1.0.2 | EA / pass mark | Verdict |
|---|---|---|---|
| Track code | `hockenheim`, a new code (Swofty 1.5 `track.add`), copy slot `zandvoort` | a free existing code (KMT lesson 1) | WARN: **kept by the user's decision (30 Nov)**; career weekends untested on it |
| `pkg_audit` | 0 foreign, 0 leftovers, 1,089 MB, 89 MB duplicate | 0 unreferenced foreign | PASS |
| Private art | EA's and Pajko's work: builds `…_PRIVATE.zip`, nothing licensed in git | rule | PASS (our builds) |
| README inside the addon | none | credits, install, known issues, changelog (Dubai lesson 67) | MISSING |

## 2. AI (`ea_audit.py`, `method_audit.py`, `ai_difficulty.py`, `origin_test.py`)

| Check | Hockenheim 1.0.2 | EA (28 tracks) | Verdict |
|---|---|---|---|
| Car model (7 table types) | generated: McLaren 2026 acceleration tops 311.3 / 308.5 / 323.3 km/h | Bahrain 294.4 / 289.2 / 339.3 (Spa the same) | **FAIL** |
| Overtake gain (records) | **+0.0 km/h** (317.3 in medium and overtake) | +9.5..+27, median 19.1 | **FAIL** |
| Pace level (target / model) | 1.0190 / 1.0244 | 1.0239 / 1.0075 | WARN (measured on the wrong car) |
| Level against physics at 100% | 1.113 (records ÷ EA car's physics lap) | p10–p90 1.101–1.130, median 1.115 | PASS |
| Level at the easiest step | 1.329 | p10–p90 1.355–1.428 | FAIL (easy AI too quick) |
| Braking by difficulty (hardest 50 m) | 27.9 → 40.2 m/s², 8–25% over EA at every step | 23.7 → 37.3, within 5% | **FAIL** |
| Records' braking ÷ car model | median 2.17, max 5.0 | 0.85–0.98 | **FAIL** |
| Records' corner speeds against physics (`stock_cue`) | T2 86 vs 119 km/h, hairpin 55 vs 65, Sachs 97 vs 119, Südkurve 130 vs 187 | at the physics' shape | **FAIL** (the race shows it: below) |
| Spikes | one-sample step **59.8 km/h** (sample 165, 709 of 1,188 records) | none > 40 km/h | **FAIL** |
| Record shape spread | CV 4.6% | ~4.5% | PASS |
| Records origin (`origin_test`, line + route) | median **+12 m** (IQR 42) | within ±10 m | FAIL (marginal) |
| Line smoothness | TV 0.088 /km, max step 0.0101 | 0.063–0.30; 0.004–0.019 | PASS |
| Brake lines | 15 (3.3 /km), 1–3 per corner, braking modifiers 1.0, curvature 0.89–1.28 | 1.0; 0.81–1.50 | PASS |
| 2026 team gaps | Ferrari −1.27% … Williams +0.70%; Cadillac and all five My Team cars the same **+1.73%** | EA's per-track gaps (team laps) | FAIL |
| 2025 ÷ 2026 | 1.005..1.006; the 2025 records are the 2026 records with other difficulty labels | 0.986..1.002 | FAIL |
| F2 ÷ F1 2026 | 1.140..1.154 | 1.095..1.113 | **FAIL** |
| Slider (`ai_track_difficulties.*.time`) | 80.17 → 69.95 s, 71.24 s at 100%: not this package's records (78.41 s at 100%, McLaren 2026, ERS 0); slider ÷ records 0.968–0.974 at every step | the package's own records, EA's way (Dubai lesson 67) | **FAIL** |

## 3. Race AI (the user's race, 30 Nov: 5 laps, 22 cars, the user in Verstappen's car, difficulty not in the recording)

| Check | Result | Pass mark | Verdict |
|---|---|---|---|
| Finishers | all 22 | all | PASS |
| Stops away from the pits | none | none | PASS |
| Drops under 60 km/h | every AI car, every lap, at the hairpin (2,083–2,110 m, 40–58 km/h); the user 59–62 | none (lesson 56: the same place every lap is the track) | WARN: the records' hairpin speed (55) is under physics (65) |
| AI ÷ user (median best ÷ best) | 1.023 (AI fastest 1.008) | Bahrain ~1.02 at 60 | NEEDS USER: the difficulty used |
| Corner minima, AI median − user | T1 −18, T2 −4, hairpin −7, T8 −10, T12 −7, Sachs −4, Südkurve +5 km/h; top speed +11 | — | matches the records' shape: slow in corners, fast on straights |

## 4. The braking cue

| Corner | AI slowest (records) | The rule's red (lesson 63) | The user's braking (median, laps 2–5) | `stock_cue` lead vs EA |
|---|---|---|---|---|
| T1 Nordkurve | 242 km/h | 180 m | ~180 m | — (fast) |
| T2 | 115 | 754 | ~720 | +15 (EA band −37..−22) |
| T6 hairpin | 77 | 2,003 | ~1,978 | +22 (EA −37..−22) |
| T8 | 113 | 2,731 | ~2,730 | −5 |
| T13 Sachs | 123 | 3,683 | ~3,692 | −17 |
| T16 Südkurve | 160 | 4,101 | ~4,095 | −35 |

The rule's red falls within 2–9 m of the user's braking at four corners, and 25–34 m after it at T2 and the hairpin.
Whether the user braked at red in this race isn't known: NEEDS USER (no fix without a felt problem, Article 3). The
re-timed records move every corner's slowest point, so the cue is measured again on the build.

## 5. Pit system (`pit_system.py`)

| Check | Result | Pass mark | Verdict |
|---|---|---|---|
| Garages, boxes | 24 PitGarage, 12 PitBox, 12 F1Garage (My Team's 11th and 12th in their layers) | 24 / 12 / 12 | PASS |
| F1Garage facing | 10.9–12.8° to the lane's travel | along the travel | PASS |
| Working paths | AI pit route: overhead SIGN faces 7.7–17.7 m up (gantries); My Team garages 21–24: WALL/DEFA faces at their door | no wall at car height within 1.5 m | WARN: to look at in game (My Team pit stops) |
| AI pit gates on the floor | 79 gates 0.11–0.20 m above the collision | KMT −0.07..+0.02 m | WARN: Codemasters' own collision; no bumps reported |

## 6. Database (against EA's rules, read off the 25 stock tracks)

| Value | 1.0.2 | EA's rule | Verdict |
|---|---|---|---|
| F1 race laps | 64 (292.7 km) | fewest over 305 km: **67** | FAIL |
| F1 sprint | 21 (96.1 km) | fewest over 100 km: **22** | FAIL |
| F2 | 40, 40, 40 | sprint over ~120 km, feature over ~170 km: **27, 38, 0** (`f2`: 38, 27, 27) | FAIL |
| Fuel | Zandvoort-like figures (F1 2026 1.06 kg/lap) | Bahrain's × full-throttle ratio 0.829 (kuwaitpkg.fuel): 1.09 | FAIL (small) |
| ERS race cap | 8.0 MJ = 1.75 MJ/km | 1.42 MJ/km = 6.495 MJ (the user's margin) | FAIL |
| ERS qualifying | 7.5 MJ | the net-zero rule's cap | FAIL (set on the re-timed records) |
| Override point | detection 0.915 (Südkurve), activation 0.943 | apex −3 m of the slow corner onto the longest straight (T2 → Parabolika), +107 m | FAIL |
| AI traffic rules | Zandvoort's 20 / 20 / 20 within 100 m | a permanent circuit's (Bahrain, Abu Dhabi) | PASS |
| Tyres | C1 / C2 / C3 | (2019 Pirelli: C1-C3) | PASS |
| Swofty ops | f1_2025 has tyres but no fuel or laps in the ops (the manifest has them) | both, every data set (Dubai lesson 75) | FAIL |

## 7. Not run

- **Lint** (`kuwaitpkg.lint`) needs trackgen's gamedata (centerline, pit lane); this track was not built by trackgen.
  Its geometry checks are for our generated meshes; Codemasters' collision and scenery are EA's.
- **Renders** (lap and off-track survey, `camaudit`): the scenery is Codemasters' own and unchanged; no scenery change
  is proposed, so none was rendered.

## 8. Verdict and fixes, in priority order

The track itself (geometry, scenery, garages, line, brake lines) is EA's and sound. Everything that fails is in the AI
data and the database values, and each fix follows a rule already proven on KMT, the community kits and Dubai:

1. EA's car model in all 38 team folders (seven table types, Bahrain's).
2. Records re-timed on it (KMT `aicalib`, Dubai's wrapper: two rounds, EA's braking by difficulty, grade), 2026 team
   gaps from EA's team laps (`teambalance`), laid out from the timing line (`vpshift`); spike gate.
3. Car packages at EA's ratios (2025, F2), the slider and `lb_min_time` from the package's own records.
4. Database by rule (`tools/hockenheim/db_hoc.py`): laps, fuel, ERS, override point, ops for every data set.
5. Swofty README.

## 9. Result: 1.1.0 (30 Nov 2026, `builds/1.1.0/NOTES.md`)

Fixes 1-5 shipped. AI: EA's car model; overtake gain +18.8; pace +0.1%; braking within 4.7% at every step; origin −5 m
(IQR 5); 2025 and F2 at EA's ratios; no spike over 15.1 km/h; level 1.103 at 100%; every braking corner's red inside
EA's band. Database: 67 / 22 / 27,38,0 laps, fuel by rule, ERS 6.495 / 6.0 MJ by the rules, override at T2. Open:
the easiest-step AI level (WARN), records ÷ car braking 0.66 (WARN, as Aragón), My Team garage walls and the career on
a new code (NEEDS USER).

## 10. 1.1.1 (30 Nov 2026, `builds/1.1.1/NOTES.md`)

The user's 1.1.0 race: the AI within 0-7 km/h of the user at every corner (1.0.2: 4-18) and +3 at the top (+11); AI ÷
user 1.018. ERS refitted on the model calibrated with the user's laps (net −0.32 → +0.07 MJ a lap); the overtake
markup moved to T2 with the handling values. Overtake mode on lap 1 is the game's global rule (NEEDS USER: a stock-track
control).

## 11. 1.1.2 (1 Dec 2026, `builds/1.1.2/NOTES.md`)

The user's 1.1.1 race at 60: the AI 3.9% slower over a lap but 9 km/h faster on the Parabolika, where 1.1.0's overtake
point (T2) gave it overtake mode on a full battery. The point goes back to the end of the lap (EA's pattern; lesson 10);
ERS from EA's nearest tracks (lesson 9). Lap-1 overtake mode is independent of the track's point (NEEDS USER: a stock
race start).
