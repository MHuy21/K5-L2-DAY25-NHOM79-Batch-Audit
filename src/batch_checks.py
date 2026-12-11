"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Two kinds of rules, found by name:
  rule_*(box, ctx)        -> list of E codes for one box
  batch_rule_*(lot, ctx)  -> {"flag": bool, "type": "L-…", "evidence": {...}} for a whole lot
`lot` is the list of every box in the lot (all frames). `ctx` gives ctx.points_in(box),
ctx.ground_z(box) and ctx.neighbors(box, r), each read from the frame the box belongs to.
Box rules are the three from Day 24. Lot rules cover L-Z, L-SIZE, L-XY, L-YAW and L-OTHER, with the
thresholds of ket-qua/audit_plan.md; lots are compared with each other through ctx.peers.
goi_y_* values in the evidence are starting parameters for fix_lot.py, to be confirmed by opening boxes.
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
CAR_TYPICAL = (4.42, 1.80, 1.55)  # typical VF Car length, width, height
LOT_TYPES = ("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")
MAX_RANGE = 50.0


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes):
        self.lot_dir = Path(lot_dir)
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            self._points[frame] = np.fromfile(path, dtype="<f4").reshape(-1, 4)
        return self._points[frame]

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in(self, box):
        pts, u, v = self.footprint(box)
        return pts[(u <= box["l"] / 2) & (v <= box["w"] / 2) & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        pts, u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]


def base(box):
    return box["z"] - box["h"] / 2


# ---- Box rules (Day 24). Each returns a list of E codes. ----

def rule_base(box, ctx):
    ground = ctx.ground_z(box)
    return ["E2"] if ground is not None and abs(base(box) - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = [(low * 0.85, high * 1.15) for low, high in SIZES[box["label"]]]
    return ["E3"] if any(not low <= box[k] <= high for k, (low, high) in zip("lwh", bounds)) else []


def rule_points(box, ctx):
    # Few points are a reason to look for E6, but a real object far away or occluded also has few.
    return ["E6"] if len(ctx.points_in(box)) < 5 else []


# ---- Lot rules. Each returns {"flag", "type", "evidence"}. ----
# Thresholds come from ket-qua/audit_plan.md. "Peers" are the other lots: when every lot is off
# the same way it is the model's habit, not a lot-wide error of one lot.

SHIFTS = np.arange(-1.2, 1.2001, 0.1)            # metres, horizontal search around each box
TURNS = np.radians(np.arange(-30.0, 30.01, 2.5))  # radians, yaw search around each box


def med(values):
    values = [v for v in values if v is not None]
    return float(statistics.median(values)) if values else None


def fit_offsets(lot, ctx):
    """Horizontal shift and turn that put the most above-ground LiDAR points inside the Car boxes.

    One common shift and turn is searched for the whole lot, so single bad boxes cancel out.
    Returns (dx, dy, yaw in degrees, boxes used): what would have to be ADDED to the boxes.
    """
    gx, gy = (g.ravel() for g in np.meshgrid(SHIFTS, SHIFTS))
    shift_score, turn_score, used = np.zeros(len(gx)), np.zeros(len(TURNS)), 0
    for box in (b for b in lot if b["label"] == "Car"):
        ground = ctx.ground_z(box)
        floor = (ground if ground is not None else base(box)) + 0.3  # skip road returns
        pts = ctx.points(box["frame"])
        reach = math.hypot(box["l"], box["w"]) / 2 + 1.7
        near = pts[(np.abs(pts[:, 0] - box["x"]) <= reach) & (np.abs(pts[:, 1] - box["y"]) <= reach)
                   & (pts[:, 2] >= floor) & (pts[:, 2] <= floor + box["h"])]
        if len(near) > 800:
            near = near[::len(near) // 800 + 1]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        dx, dy = near[:, 0] - box["x"], near[:, 1] - box["y"]
        u, v = c * dx + s * dy, -s * dx + c * dy
        du, dv = c * gx + s * gy, -s * gx + c * gy
        shifted = ((np.abs(u[None, :] - du[:, None]) <= box["l"] / 2)
                   & (np.abs(v[None, :] - dv[:, None]) <= box["w"] / 2)).sum(axis=1)
        if shifted.max() < 20:
            continue
        ct, st = np.cos(TURNS)[:, None], np.sin(TURNS)[:, None]
        turned = ((np.abs(ct * u + st * v) <= box["l"] / 2)
                  & (np.abs(-st * u + ct * v) <= box["w"] / 2)).sum(axis=1)
        shift_score += shifted / shifted.max()
        turn_score += turned / max(turned.max(), 1)
        used += 1
    if used < 5:
        return None
    best = shift_score >= shift_score.max() * 0.995  # centre of the plateau, not its first cell
    turn = turn_score >= turn_score.max() * 0.995
    return (round(float(gx[best].mean()), 3), round(float(gy[best].mean()), 3),
            round(float(np.degrees(TURNS[turn]).mean()), 1), used)


def lot_stats(lot, ctx):
    """Every per-lot measurement, computed once and cached on the context."""
    if getattr(ctx, "stats", None) is not None:
        return ctx.stats
    classes = {}
    for cls in SIZES:
        group = [b for b in lot if b["label"] == cls]
        if len(group) < 5:
            continue
        grounds = [ctx.ground_z(b) for b in group]
        classes[cls] = {
            "n": len(group),
            "base": med(base(b) for b in group),
            "above_ground": med(base(b) - g for b, g in zip(group, grounds) if g is not None),
            "l": med(b["l"] for b in group),
            "w": med(b["w"] for b in group),
            "h": med(b["h"] for b in group),
            "inside": sum(all(lo <= b[k] <= hi for k, (lo, hi) in zip("lwh", SIZES[cls]))
                          for b in group) / len(group),
        }
    pairs = reversed_ = 0
    for box in (b for b in lot if b["label"] == "Cyclist"):
        cars = [o for o in ctx.neighbors(box, 8.0) if o["label"] == "Car"]
        if not cars:
            continue
        car = min(cars, key=lambda o: math.hypot(o["x"] - box["x"], o["y"] - box["y"]))
        diff = abs(box["yaw"] - car["yaw"]) % math.tau
        pairs += 1
        reversed_ += min(diff, math.tau - diff) > math.radians(135)
    duplicates = sum(any(o["label"] == b["label"] and math.hypot(o["x"] - b["x"], o["y"] - b["y"]) < 0.5
                         for o in ctx.neighbors(b, 0.5)) for b in lot)
    total = max(len(lot), 1)
    ctx.stats = {
        "classes": classes,
        "cyc_pairs": pairs,
        "cyc_reversed": reversed_ / pairs if pairs else 0.0,
        "fit": fit_offsets(lot, ctx),
        "few_points": sum(bool(rule_points(b, ctx)) for b in lot) / total,
        "duplicate": duplicates / total,
    }
    return ctx.stats


def result(flag, lot_type, evidence):
    return {"flag": flag, "type": lot_type if flag else "L-NONE", "evidence": evidence}


def batch_rule_base(lot, ctx):
    """L-Z: box base against the VF reference (> 0.25 m) and against the ground around it (> 0.20 m)."""
    evidence, flag = {}, False
    for cls, stat in lot_stats(lot, ctx)["classes"].items():
        key = cls.lower()
        evidence[f"median_base_{key}"] = round(stat["base"], 3)
        evidence[f"n_{key}"] = stat["n"]
        off_ref = abs(stat["base"] - REF_BASE[cls]) > 0.25
        gap = stat["above_ground"]
        if gap is not None:
            evidence[f"above_ground_{key}"] = round(gap, 3)
        off_ground = cls in ("Car", "Cyclist", "Pedestrian") and gap is not None and abs(gap) > 0.20
        # The reference moves with the terrain, so the ground around the box decides for Car;
        # Cyclist and Pedestrian need both to agree; Truck and Bus only have the reference.
        if cls == "Car":
            hit = off_ground if gap is not None else off_ref
        elif cls in ("Truck", "Bus"):
            hit = off_ref
        else:
            hit = off_ref and (gap is None or off_ground)
        if hit:
            flag = True
            evidence[f"ref_{key}"] = REF_BASE[cls]
            if gap is not None:
                evidence[f"goi_y_dz_{key}"] = round(-gap, 2)
    return result(flag, "L-Z", evidence)


def batch_rule_size(lot, ctx):
    """L-SIZE: median l, w, h of Car and Cyclist more than 8 % away from the other lots."""
    evidence, flag = {}, False
    peers = getattr(ctx, "peers", [])
    for cls in ("Car", "Cyclist"):
        stat = lot_stats(lot, ctx)["classes"].get(cls)
        others = [p["classes"][cls] for p in peers if cls in p["classes"]]
        if not stat or not others:
            continue
        ratios = {k: stat[k] / med(o[k] for o in others) for k in "lwh"}
        inside, peer_inside = stat["inside"], med(o["inside"] for o in others)
        off = any(abs(r - 1) > 0.08 for r in ratios.values())
        # A Car lot that matches the VF typical size better than its peers do is not the broken one.
        if cls == "Car":
            off = off and any(abs(stat[k] / ref - 1) > 0.08 for k, ref in zip("lwh", CAR_TYPICAL))
        outside = inside < 0.70 and peer_inside - inside > 0.20
        if off or outside:
            flag = True
            key = cls.lower()
            evidence.update({f"n_{key}": stat["n"], f"inside_4_3_{key}": round(inside, 2),
                             f"inside_4_3_peers_{key}": round(peer_inside, 2)})
            for k in "lwh":
                evidence[f"median_{k}_{key}"] = round(stat[k], 2)
                evidence[f"ratio_{k}_{key}"] = round(ratios[k], 3)
                evidence[f"goi_y_scale_{k}_{key}"] = round(1 / ratios[k], 3)
    return result(flag, "L-SIZE", evidence)


def batch_rule_xy(lot, ctx):
    """L-XY: the shift that best fits the points is more than 0.20 m from the other lots' shift."""
    fit = lot_stats(lot, ctx)["fit"]
    others = [p["fit"] for p in getattr(ctx, "peers", []) if p["fit"]]
    if not fit or not others:
        return result(False, "L-XY", {})
    dx = fit[0] - med(o[0] for o in others)
    dy = fit[1] - med(o[1] for o in others)
    evidence = {"n_car": fit[3], "fit_dx": fit[0], "fit_dy": fit[1],
                "peers_dx": round(fit[0] - dx, 3), "peers_dy": round(fit[1] - dy, 3),
                "goi_y_dx": round(dx, 2), "goi_y_dy": round(dy, 2)}
    return result(math.hypot(dx, dy) > 0.20, "L-XY", evidence)


def batch_rule_yaw_cyclist(lot, ctx):
    """L-YAW: more than 30 % of Cyclists point against the nearest Car within 8 m (n >= 8)."""
    stat = lot_stats(lot, ctx)
    evidence = {"cyc_pairs": stat["cyc_pairs"], "cyc_reversed_share": round(stat["cyc_reversed"], 2)}
    return result(stat["cyc_pairs"] >= 8 and stat["cyc_reversed"] > 0.30, "L-YAW", evidence)


def batch_rule_yaw_car(lot, ctx):
    """L-YAW: Car boxes need a common turn more than 10 degrees away from the other lots' turn."""
    fit = lot_stats(lot, ctx)["fit"]
    others = [p["fit"] for p in getattr(ctx, "peers", []) if p["fit"]]
    if not fit or not others:
        return result(False, "L-YAW", {})
    turn = fit[2] - med(o[2] for o in others)
    evidence = {"n_car": fit[3], "fit_yaw_deg": fit[2], "goi_y_dyaw_rad_car": round(math.radians(turn), 3)}
    return result(abs(turn) > 10.0, "L-YAW", evidence)


def batch_rule_other(lot, ctx):
    """L-OTHER: boxes with < 5 points, or stacked duplicates, over twice the other lots' share (>= 10 %)."""
    stat, peers = lot_stats(lot, ctx), getattr(ctx, "peers", [])
    evidence, flag = {}, False
    for key in ("few_points", "duplicate"):
        typical = med(p[key] for p in peers) or 0.0
        evidence[f"{key}_share"] = round(stat[key], 3)
        evidence[f"{key}_peers"] = round(typical, 3)
        flag = flag or (stat[key] >= 0.10 and stat[key] > 2 * typical)
    return result(flag, "L-OTHER", evidence)


def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}"))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, boxes):
    rows = []
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        med = {k: statistics.median(b[k] for b in group) for k in "lwh"}
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
        rows.append((name, cls, len(group), *(round(med[k], 2) for k in "lwh"),
                     round(inside / len(group), 2), round(statistics.median(base(b) for b in group), 2)))
    return rows


def run(lots):
    box_rules = [(n, f) for n, f in globals().items() if n.startswith("rule_") and callable(f)]
    lot_rules = [(n, f) for n, f in globals().items() if n.startswith("batch_rule_") and callable(f)]
    report, flags, table = [], [], []
    loaded = {}
    for name, (lot_dir, path) in lots.items():
        boxes = read_lot(path)
        ctx = LotContext(lot_dir, boxes)
        for box in boxes:
            for rule_name, rule in box_rules:
                flags.extend((name, box["frame"], box["box_id"], box["label"], code, rule_name)
                             for code in rule(box, ctx))
        lot_stats(boxes, ctx)  # every lot is measured before any lot is compared
        loaded[name] = (boxes, ctx)
    for name, (boxes, ctx) in loaded.items():
        ctx.peers = [other.stats for key, (_, other) in loaded.items() if key != name]
        entries = []
        for rule_name, rule in lot_rules:
            result_ = rule(boxes, ctx)
            if result_.get("type") not in LOT_TYPES or not isinstance(result_.get("evidence", {}), dict):
                raise ValueError(f"{rule_name} trả type ngoài {LOT_TYPES} hoặc evidence không phải dict")
            if result_.get("flag"):
                entries.append({"lot": name, "flag": True, "type": result_["type"],
                                "evidence": result_.get("evidence", {}), "rule": rule_name})
        report.extend(entries or [{"lot": name, "flag": False, "type": "L-NONE", "evidence": {}}])
        table.extend(class_table(name, boxes))
    print("lot | fit_dx | fit_dy | fit_yaw_deg | n_car | cyc_pairs | cyc_nguoc | it_diem | trung_box", file=sys.stderr)
    for name, (_, ctx) in loaded.items():
        st = ctx.stats
        fit = st["fit"] or ("-", "-", "-", 0)
        print(f"{name} | {fit[0]} | {fit[1]} | {fit[2]} | {fit[3]} | {st['cyc_pairs']} | "
              f"{st['cyc_reversed']:.2f} | {st['few_points']:.3f} | {st['duplicate']:.3f}", file=sys.stderr)
    print("lot | class | n | base | day_tru_mat_dat", file=sys.stderr)
    for name, (_, ctx) in loaded.items():
        for cls, c in ctx.stats["classes"].items():
            gap = "-" if c["above_ground"] is None else f"{c['above_ground']:.3f}"
            print(f"{name} | {cls} | {c['n']} | {c['base']:.3f} | {gap}", file=sys.stderr)
    return report, flags, table


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--out", type=Path, default=Path("batch_report.json"))
    parser.add_argument("--flags", type=Path, help="ghi cờ từng box ra CSV")
    args = parser.parse_args()
    try:
        report, flags, table = run(find_lots(args.data, args.fixed))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.flags:
        with args.flags.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("lot", "frame", "box_id", "class", "code", "rule"))
            writer.writerows(flags)
    print("lot | class | n | l | w | h | trong_bang_4_3 | base")
    for row in table:
        print(" | ".join(map(str, row)))
    flagged = [f"{e['lot']}:{e['type']}" for e in report if e["flag"]]
    print(f"{len(flags)} cờ box, lô có cờ: {', '.join(flagged) or 'không'} -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
