Hockenheim for F1 25 - 1.1.2 (private edition)
================================================

Credits
-------
- Track, scenery and AI line: Codemasters' own Hockenheim from F1 2019 (EA / Codemasters).
- Conversion to F1 25 and the Swofty addon (1.0.2): Pajko. 1.1.0 is his addon with the changes below; his addon id
  (pajko.hockenheim), track code (hockenheim) and copy slot (Zandvoort) are unchanged.
- 1.1.0: AI data and database values re-derived against EA's stock tracks with the tools of the Kuwait Motor Town,
  Dubai Autodrome and MotorLand Aragon projects. Private: for the user's own use, not for distribution.

Install
-------
1. Back up your saves before using it in Career.
2. In Swofty, remove or disable Hockenheim 1.0.2 (the same id: two installs of one track clash).
3. Install this addon (Hockenheim 1.1.0) and activate it.

What changed from 1.0.2 (the track's look and layout are unchanged)
------------------------------------------------------------------
AI
- The AI car model is EA's: every team's acceleration, braking, cornering, cruising, throttle, car characteristics
  and ERS-boost tables are Bahrain's own (1.0.2's were generated: 17 km/h too fast in normal running, 16 km/h short
  in overtake mode).
- Every AI pace record re-timed on that car round Codemasters' line, at EA's level: the AI now takes corners at the
  car's real speed (1.0.2's were up to 25-40 km/h slow in the slow corners and too fast on the straights), gains
  +18.8 km/h in overtake mode (EA's tracks +9.5..+27; 1.0.2: 0), and brakes as hard as EA's AI at every difficulty.
- Records laid out from the timing line, as EA's (they were 12 m late on average, scattered over 42 m).
- 2026 team gaps from EA's own (weighted on Brazil and Melbourne, the most similar stock tracks); 1.0.2 gave Cadillac
  and every My Team car the same gap.
- 2025 cars and F2 cars at EA's pace relative to the 2026 car (F2 was ~4% too slow).
- The generic car (fom_car) follows McLaren as in EA's files; a 55 km/h one-sample speed spike at T2 is gone.
- Difficulty slider and lb_min_time from this track's own AI records (1.0.2's slider read 71.2 s at 100% against
  the AI's own 74.2 s).
Database (every value by EA's rule, in every data set)
- Race 67 laps (306.5 km; was 64), sprint 22 (was 21), F2 27 / 38 (was 40 / 40).
- Fuel from EA's Bahrain figures x Hockenheim's full-throttle share.
- ERS: race harvest cap 6.495 MJ (1.42 MJ/km; was 8.0 MJ), qualifying 6.4 MJ. Deploy 0.75, derate 0.25, harvest
  torque 0.85: EA's own settings of the stock tracks most like Hockenheim in energy (Austria, Mexico, Abu Dhabi).
- 2026 overtake (override) detection 3 m before the Suedkurve's apex, activation 107 m after, onto the main straight:
  EA's own points are all at the end of the lap. The markup triggers follow, 22 m later (EA's offset in Bahrain).

Known issues
------------
- Track code "hockenheim" is a new code (Swofty imported track). Career weekends on new codes crashed on another
  track (Kuwait Motor Town); if a Career weekend crashes here, report it.
- Time Trial on Swofty-added tracks is not supported by Swofty 1.6.5.
- Overtake mode is available from lap 1: the game's own rule for every track (gamedatabases: drs_allowed_lap
  RaceStart = 1), not this track's files.
- At the easiest AI difficulty the AI is a little quicker than on EA's tracks (records / physics 1.32 vs EA's
  1.36-1.43); difficulty 100 is at EA's median.

Changelog
---------
1.1.2 (1 Dec 2026)   Overtake point back to the end of the lap (Suedkurve onto the main straight), as EA's tracks:
                     1.1.0-1.1.1 had it at T2, so the AI ran the whole Parabolika in overtake mode on a full battery
                     and gained ~9 km/h there. ERS from EA's nearest tracks (deploy 0.75, derate 0.25, torque 0.85).
1.1.1 (30 Nov 2026)  ERS fitted to Hockenheim: deploy 0.8 -> 0.75, derate 0.3 -> 0.2, harvest torque 1.0 -> 0.8,
                     qualifying cap 6.0 -> 6.4 MJ (1.1.0's lap lost ~0.3 MJ in medium mode; now nets ~+0.07 MJ).
                     The track markup's overtake triggers moved to T2 with the handling values (1.1.0 had moved
                     only the handling values; the markup still showed the Suedkurve). AI, track and every other
                     value unchanged.
1.1.0 (30 Nov 2026)  AI on EA's car model and re-timed to EA's level; database by EA's rules (above).
1.0.2                Pajko's release.
