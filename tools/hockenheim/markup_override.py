"""The 2026 overtake (override) triggers in the track markup, moved to agree with the handling values (1.1.1).

EA defines the overtake point twice: the 2026 car's handling `TrackSettings` (our manifest `ers`:
OverrideDetection/ActivationLapProgress) and the track markup's `ers_over_det` / `ers_over_act` triggers (0.003 lap each).
In EA's Bahrain they agree, the handling values a consistent 0.0041 / 0.0043 lap (22-23 m) before the markup (KMT
research/game_decode/database.md section 6). Pajko's 1.0.2 had both at 0.915 / 0.943 (the Suedkurve); 1.1.0 moved the
handling values to T2 by EA's rule (0.1843 / 0.2077) and left the markup at the Suedkurve, so the two disagreed (the
user, 30 Nov: overtake mode "from the get go"; that turned out to be the game's own lap rule, but the disagreement is
ours). Here each trigger starts 22 m (Bahrain's offset) after its handling value and keeps EA's 0.003-lap length.

    python markup_override.py <in.erp> <out.erp> <detection> <activation> [lap_m=4573]"""
import json, sys
from pathlib import Path

NAMES = {"ers_override_detection_1": 0, "ers_override_activation_1": 1}
OFFSET_M = 22.0
LEN = 0.003


def main(src, dst, det, act, lap_m="4573"):
    from egoformats.erp import Erp
    from egoformats import bxml
    from kuwaitpkg.aigen import replace_data
    det, act, lap_m = float(det), float(act), float(lap_m)
    e = Erp.read(src); res = list(e.resources)
    i = next(k for k, r in enumerate(res) if r.type == "TM")
    raw = res[i].fragments[0].data()
    doc = bxml.parse(raw)
    assert bxml.encode_stream(doc) == raw, "markup does not round-trip byte for byte: not editing it"
    want = [det + OFFSET_M / lap_m, act + OFFSET_M / lap_m]
    moved = []

    def walk(n):
        if n.name == "MarkupElement":
            a = dict(n.attrs)
            if a.get("Name") in NAMES:
                s = want[NAMES[a["Name"]]]
                new = {"Start": f"{s:.4f}", "End": f"{s + LEN:.4f}"}
                moved.append({"name": a["Name"], "from": [a["Start"], a["End"]], "to": [new["Start"], new["End"]]})
                n.attrs = [(k, new.get(k, v)) for k, v in n.attrs]
        for c in n.children:
            walk(c)
    walk(doc.root)
    assert len(moved) == 2, moved
    res[i] = replace_data(res[i], [bxml.encode_stream(doc)] + [f.data() for f in res[i].fragments[1:]])
    e.resources = res; e.write(dst)
    print(json.dumps(moved, indent=1))


if __name__ == "__main__":
    main(*sys.argv[1:])
