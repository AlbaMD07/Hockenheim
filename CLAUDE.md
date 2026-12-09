# Hockenheim for F1 25 (2026 season content): standing rules

The base is **Pajko's Swofty addon `pajko.hockenheim` 1.0.2**: Codemasters' own F1 2019 Hockenheim converted to F1 25
(`source/SOURCE.md`). This project audits and completes it by the method of Dubai-Autodrome (`docs/CONSTITUTION.md`,
copied from Dubai; `../Dubai-Autodrome/docs/REPORT_LESSONS.md`) with Kuwait Motor Town's tools (`../kuwait-f1-mod`).
**Never change anything in the KMT, Dubai or MotorLand repositories:** use their tools from a working copy, or wrap them.

- **Audit mode first** (constitution Part III): `docs/reviews/HOCKENHEIM_AUDIT.md` was written before any fix. Every fix
  is a rule already proven elsewhere, with its numbers in the build's NOTES.md and its lesson in `docs/LESSONS.md`.
- **The track code stays `hockenheim`** (the user, 30 Nov 2026), Pajko's Swofty imported-track code, copy slot
  `zandvoort`. Our standing rule elsewhere is a free existing code (KMT lesson 1: the career crashed at a new code); the
  user chose to keep this one. If a career weekend crashes, that is the first suspect.
- **Deliverable:** the Swofty addon only (no EGO zip), private: `hockenheim_<ver>_PRIVATE.zip`. The art is EA's and
  the conversion Pajko's: nothing from the package is ever committed; only scripts, measurements and docs.
- **Judge everything against EA's stock tracks and EA's own data**, never against what Pajko or anyone else did.
  The yardstick files: the user's `Dubai_game_files.zip` (`source/SOURCE.md`), unpacked into the KMT working copy.
- **Codemasters' geometry, scenery, collision, garages and AI line are EA's** and are kept as they are. Changing how
  the track looks or plays beyond an asked fix is proposed first, with what it changes and costs, and waits for a yes.
- AI: EA's car model (seven table types, Bahrain's) before anything is re-timed; records laid out from the timing line
  (`origin_test.py` median within ±10 m); `pace_gate.py` before every zip against `data/ai_pace_reference.json`
  (changed only with a written reason); no one-sample step over 40 km/h.
- Don't ship a fix for a felt problem until a measurement differs from stock, predicts the symptom's direction and
  ranks the places as the user does; otherwise ask for a recording or offer an A/B. The user brakes at the start of
  red: their recordings measure where red is.
- **When lessons on the same topic conflict across repos (KMT, Dubai, MotorLand, this one), the most recent wins**
  (the user, 1 Dec 2026), unless EA's own data contradicts it: EA's data wins over any written lesson.
- Database values by rule (`tools/hockenheim/db_hoc.py`), written to both the manifest overrides and the Swofty ops for
  every data set. ERS: race harvest cap 1.42 MJ/km (the user's margin); deploy, derate and harvest torque from EA's own
  settings of the nearest stock tracks by energy (`ers_neighbours.py`, lesson 9; 1.1.1's calibrated fit failed its
  prediction). The overtake point is at the last corner onto the main straight, as EA's (lesson 10), and its markup
  triggers move with the manifest values (lesson 8).
- Colours never desaturated; cars 1.5 m from the white lines; flags the right way round (Germany: black, red, gold,
  top to bottom); no mesh simplification.
- Split zips over 400 MiB, with the manifest at the zip root; a sha256 for every file and for every build, recorded in
  the repo; always give the Windows `copy /b` and `certutil` commands. The user keeps the base (Pajko's 1.0.2 zip).
- **Every lesson learned is documented** in `docs/LESSONS.md`, in the same commit as its fix.
- No model identifiers in commits.

- **The fleet playbook and gates (9 Dec 2026).** At the start of a session read `../Dubai-Autodrome/docs/PLAYBOOK.md` §0–§3 and §6 (§0: working on a budget; §7: the rulings where lessons conflict; §8.3: symptom → first suspect). Before every zip run `../Dubai-Autodrome/tools/gates/trackgates.py` with this track's config (`tools/gates/README.md` there; copy `configs/watkins_glen.json`). Both are on Dubai-Autodrome's branch `claude/epic-mccarthy-q4tedp` until merged.
