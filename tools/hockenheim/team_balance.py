"""The 2026 AI team gaps from EA's own (kuwaitpkg.teambalance, as KMT, Sepang and Mugello): each team's lap / the field
median, per record, weighted over the stock tracks most like Hockenheim (KMT sepang/similar.py on the r0 build:
Brazil 1.31, Melbourne 1.90). Pajko's 1.0.2 gave Cadillac and all five My Team cars one gap (+1.73%).

    python team_balance.py <in.erp> <out.erp> <KMT_team_laps.csv.gz> <report.json>"""
import json, sys
from pathlib import Path

SIMILAR = {"brazil": 1.31, "melbourne": 1.90}


def main(src, out, laps, rep_f):
    from egoformats.erp import Erp
    from kuwaitpkg import teambalance as TB
    e = Erp.read(src); rep = {}
    e.resources = TB.build(list(e.resources), Path(laps), rep, SIMILAR)
    e.write(out)
    Path(rep_f).write_text(json.dumps(rep, indent=1, default=float))
    print("team balance:", rep.get("weights"))


if __name__ == "__main__":
    main(*sys.argv[1:])
