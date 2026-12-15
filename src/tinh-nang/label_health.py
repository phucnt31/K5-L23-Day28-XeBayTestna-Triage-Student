"""Bảng sức khỏe track nhãn: tìm ứng viên sửa nhãn chỉ từ nhãn + điểm LiDAR (không dùng dự đoán).

Chạy từ gốc repo:
    python src/tinh-nang/label_health.py
Kết quả (chứa số liệu từng track, KHÔNG commit, đã nằm trong .gitignore):
    local/can_cu_sua_nhan.md      bảng căn cứ để dán vào report/team/group_report.md sau khi xác nhận
    local/ung_vien_sua_nhan.csv   mọi ứng viên kèm bằng chứng số
    local/fixes_draft.csv         tối đa 30 dòng, nhập được vào thẻ 4 của error_triage.html
Màn hình chỉ in số đếm tổng hợp.

Không đọc predictions*.csv: mọi giá trị sửa lấy từ chính track nhãn (trung vị các frame ổn định,
yaw của frame lân cận, class đa số) và được kiểm bằng số điểm LiDAR trong hộp (support.csv).
Đây là ỨNG VIÊN: người sửa nhãn phải mở từng track trong trình xem BEV để xác nhận trước khi nộp.
"""
from __future__ import annotations

import csv
import math
import sys
from collections import Counter
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from evalkit.core import SEQS, load_seq, wrap  # noqa: E402

OUT = ROOT / "local"
MAX_FIX = 30

# Ngưỡng (giải thích trong báo cáo nếu đổi)
EMPTY_MAX_DIST = 40.0   # hộp 0 điểm ở gần hơn ngưỡng này mới coi là nhãn ma (xa hơn: có thể là SNS)
EMPTY_MIN_RUN = 3       # số frame liên tiếp 0 điểm tối thiểu
SIZE_REL_DEV = 0.25     # l*w lệch > 25% so với trung vị track
SIZE_MIN_FRAC = 0.15    # >= 15% số frame của track lệch kích thước
YAW_FLIP_DEG = 150.0    # lệch so với cả hai frame lân cận
MERGE_MAX_GAP = 3       # frame trống tối đa giữa hai track để gộp
MERGE_MAX_DIST = 2.5    # m, sai số vị trí dự báo tại frame đầu của track sau
SPLIT_JUMP = 8.0        # m, sai số so với dự báo vận tốc không đổi (p99,5 của cả gói ~9 m)


def tracks_of(L):
    out = {}
    for r in np.argsort(L["frame"], kind="stable"):
        out.setdefault(int(L["id"][r]), []).append(int(r))
    return out


def ego_chain(seq, fa, fb):
    """Ma trận đưa tọa độ frame fa về frame fb (fa < fb); None nếu qua khoảng đứt."""
    T = np.eye(3)
    for k in range(fa + 1, fb + 1):
        if seq["ego"][k] is None:
            return None
        T = seq["ego"][k] @ T
    return T


def runs(frames):
    out = []
    for f in frames:
        if out and f == out[-1][-1] + 1:
            out[-1].append(f)
        else:
            out.append([f])
    return out


def check_seq(seq):
    L, S = seq["labels"], seq["support"]
    TR = tracks_of(L)
    cands = []
    # trung vị kích thước theo class trên cả sequence (để kiểm class)
    cls_dims = {}
    for tid, rows in TR.items():
        c = Counter(int(L["cls"][r]) for r in rows).most_common(1)[0][0]
        cls_dims.setdefault(c, []).append(np.median(L["box"][rows][:, 3:6], 0))
    cls_med = {c: np.median(v, 0) for c, v in cls_dims.items() if len(v) >= 3}

    def sup(r, tid):
        return S.get(("label", int(L["frame"][r]), tid))

    for tid, rows in TR.items():
        frames = [int(L["frame"][r]) for r in rows]
        n = len(rows)
        pts = [sup(r, tid) for r in rows]
        box = L["box"][rows]

        # 1. nhãn ma: hộp 0 điểm, ở gần
        allpts = [s[0] for s in pts if s]
        near0 = [f for f, s in zip(frames, pts) if s and s[0] == 0 and s[1] < EMPTY_MAX_DIST]
        if allpts and max(allpts) == 0 and len(near0) >= EMPTY_MIN_RUN:
            d = [s[1] for s in pts if s]
            cands.append(dict(op="delete_label", seq=seq["name"], track=tid, a1=frames[0], a2=frames[-1],
                rows=n, conf=2,
                ev=f"cả track {n} frame (frame {frames[0]}–{frames[-1]}) đều 0 điểm LiDAR trong hộp; "
                   f"{len(near0)} frame ở gần hơn {EMPTY_MAX_DIST:.0f} m, khoảng cách {min(d):.1f}–{max(d):.1f} m"))
        else:
            empty = near0
            for run in runs(empty):
                if len(run) >= EMPTY_MIN_RUN or len(run) == n:
                    d = [s[1] for f, s in zip(frames, pts) if f in run and s]
                    other = [s[0] for f, s in zip(frames, pts) if f not in run and s]
                    cands.append(dict(op="delete_label", seq=seq["name"], track=tid, a1=run[0], a2=run[-1],
                        rows=len(run), conf=2 if len(run) == n else 1,
                        ev=f"{len(run)} frame liên tiếp 0 điểm LiDAR trong hộp, khoảng cách trung vị "
                           f"{np.median(d):.1f} m (< {EMPTY_MAX_DIST:.0f} m); frame khác của track: trung vị "
                           f"{np.median(other) if other else 0:.0f} điểm"))

        # 2. kích thước trôi
        area = box[:, 3] * box[:, 4]
        p = np.array([s[0] if s else 0 for s in pts])
        good = p >= max(5, np.median(p) * 0.5) if n else np.zeros(0, bool)
        ref = box[good] if good.sum() >= 3 else box
        med = np.median(ref[:, 3:6], 0)
        dev = np.abs(area / (med[0] * med[1]) - 1) > SIZE_REL_DEV
        if n >= 4 and dev.sum() >= max(2, SIZE_MIN_FRAC * n) and dev.sum() < n:
            cands.append(dict(op="set_size", seq=seq["name"], track=tid,
                a1=round(float(med[0]), 2), a2=round(float(med[1]), 2), a3=round(float(med[2]), 2),
                rows=int(dev.sum()), conf=2 if dev.sum() >= 0.3 * n else 1,
                ev=f"{int(dev.sum())}/{n} frame có l*w lệch >{SIZE_REL_DEV:.0%} so với trung vị; "
                   f"l*w từ {area.min():.2f} đến {area.max():.2f} m2; giá trị đặt = trung vị "
                   f"{int(good.sum())} frame có >= {max(5, np.median(p) * 0.5):.0f} điểm LiDAR"))

        # 3. class không nhất quán trong track
        cc = Counter(int(L["cls"][r]) for r in rows)
        maj, k = cc.most_common(1)[0]
        if len(cc) > 1:
            # chọn trong các class đã xuất hiện: class có kích thước trung vị gần kích thước track nhất
            gap_ = {c: float(np.linalg.norm((med - cls_med[c]) / cls_med[c])) for c in cc if c in cls_med}
            pick_c = min(gap_, key=lambda c: (gap_[c], -cc[c])) if gap_ else maj
            tie = sum(1 for v in cc.values() if v == cc[maj]) > 1
            if not (tie and not gap_):
                cands.append(dict(op="set_class", seq=seq["name"], track=tid, a1=pick_c, rows=n - cc[pick_c],
                    conf=2 if pick_c == maj and not tie else 1,
                    ev=f"class đổi trong track: {dict(cc)}; đặt class {pick_c} ({cc[pick_c]}/{n} frame) vì kích thước "
                       f"trung vị {med[0]:.1f}x{med[1]:.1f}x{med[2]:.1f} m gần trung vị class {pick_c} nhất "
                       f"(lệch {gap_.get(pick_c, float('nan')):.0%})"))
        elif maj in cls_med and len(cls_med) >= 2 and n >= 5:
            dist = {c: float(np.linalg.norm((med - m) / m)) for c, m in cls_med.items()}
            best = min(dist, key=dist.get)
            if best != maj and dist[maj] > 0.6 and dist[best] < 0.25:
                cands.append(dict(op="set_class", seq=seq["name"], track=tid, a1=best, rows=n, conf=1,
                    ev=f"cả track class {maj} nhưng kích thước {med[0]:.1f}x{med[1]:.1f}x{med[2]:.1f} m "
                       f"lệch {dist[maj]:.0%} so với trung vị class {maj}, chỉ lệch {dist[best]:.0%} "
                       f"so với class {best} (trung vị trong sequence)"))

        # 4. hướng lật tại một frame
        y = box[:, 6]
        for i in range(n):
            nb = [j for j in (i - 1, i + 1) if 0 <= j < n and abs(frames[j] - frames[i]) == 1]
            if not nb:
                continue
            d = [abs(math.degrees(float(wrap(y[i] - y[j])))) for j in nb]
            if min(d) > YAW_FLIP_DEG:
                if len(nb) == 2 and abs(math.degrees(float(wrap(y[nb[0]] - y[nb[1]])))) > 30:
                    continue  # hai lân cận không thống nhất: không chắc
                new = float(wrap(y[nb[0]]))
                cands.append(dict(op="set_yaw", seq=seq["name"], track=tid, a1=frames[i],
                    a2=round(new, 3), rows=1, conf=2 if len(nb) == 2 else 1,
                    ev=f"frame {frames[i]} yaw lệch {min(d):.0f} độ so với frame lân cận "
                       f"({len(nb)} lân cận thống nhất); đặt bằng yaw lân cận {new:.3f} rad; "
                       f"{pts[i][0] if pts[i] else '?'} điểm LiDAR trong hộp"))

        # 5. nhảy vị trí trong track -> tách. Frame cách nhau ~1 s nên dùng sai số so với
        #    dự báo vận tốc không đổi (đã bù xe thu), không dùng quãng di chuyển thô.
        def resid(i):
            if i < 2 or not (frames[i] == frames[i - 1] + 1 == frames[i - 2] + 2):
                return None
            T1, T2 = ego_chain(seq, frames[i - 2], frames[i - 1]), ego_chain(seq, frames[i - 1], frames[i])
            if T1 is None or T2 is None:
                return None
            p0 = (T1 @ np.array([box[i - 2][0], box[i - 2][1], 1.0]))[:2]
            p1 = box[i - 1][:2]
            pr = (T2 @ np.array([*(2 * p1 - p0), 1.0]))[:2]
            return float(np.hypot(*(box[i][:2] - pr)))
        for i in range(2, n - 2):
            r0, r2 = resid(i), resid(i + 2)
            if r0 is None or r2 is None or r0 <= SPLIT_JUMP:
                continue
            # đoạn sau chỗ nhảy phải mượt (là một vật khác chạy đều), không phải một frame lỗi
            if r2 < 1.5 and (resid(i + 1) is None or resid(i + 1) > 2.0):
                cands.append(dict(op="split", seq=seq["name"], track=tid, a1=frames[i], rows=n - i, conf=1,
                    ev=f"frame {frames[i]} lệch {r0:.1f} m so với vị trí dự báo theo vận tốc (đã bù xe thu), "
                       f"đoạn sau mượt lại (sai số {r2:.1f} m); điểm LiDAR "
                       f"{pts[i - 1][0] if pts[i - 1] else '?'} -> {pts[i][0] if pts[i] else '?'}"))

    # 6. hai track nhãn nối tiếp nhau = cùng vật bị đổi ID -> gộp
    ends = {tid: rows for tid, rows in TR.items() if len(rows) >= 2}
    for a, ra in ends.items():
        fa_last = int(L["frame"][ra[-1]])
        best = None
        for b, rb in TR.items():
            if b == a:
                continue
            fb0 = int(L["frame"][rb[0]])
            gap = fb0 - fa_last - 1
            if not 0 <= gap <= MERGE_MAX_GAP:
                continue
            if Counter(L["cls"][ra]).most_common(1)[0][0] != Counter(L["cls"][rb]).most_common(1)[0][0]:
                continue
            T = ego_chain(seq, fa_last, fb0)
            if T is None:
                continue
            # dự báo vị trí bằng vận tốc 2 frame cuối của track trước
            f1, f2 = int(L["frame"][ra[-2]]), fa_last
            T12 = ego_chain(seq, f1, f2)
            p2 = np.array([L["box"][ra[-1]][0], L["box"][ra[-1]][1]])
            v = np.zeros(2)
            if T12 is not None and f2 > f1:
                p1 = (T12 @ np.array([L["box"][ra[-2]][0], L["box"][ra[-2]][1], 1.0]))[:2]
                v = (p2 - p1) / (f2 - f1)
            steps = fb0 - fa_last
            pred = (T @ np.array([*(p2 + v * steps), 1.0]))[:2]
            err = float(np.hypot(*(np.array(L["box"][rb[0]][:2]) - pred)))
            la = np.median(L["box"][ra][:, 3] * L["box"][ra][:, 4])
            lb = np.median(L["box"][rb][:, 3] * L["box"][rb][:, 4])
            if err < MERGE_MAX_DIST and 0.7 < la / lb < 1.43 and (best is None or err < best[1]):
                best = (b, err, gap, la, lb)
        if best:
            b, err, gap, la, lb = best
            cands.append(dict(op="merge", seq=seq["name"], track=a, a1=b, rows=len(TR[b]),
                conf=2 if gap <= 1 and err < 1.0 else 1, err=err,
                ev=f"track {a} kết thúc frame {fa_last}, track {b} bắt đầu sau {gap} frame trống, "
                   f"lệch {err:.2f} m so với vị trí dự báo; cùng class; l*w {la:.2f} vs {lb:.2f} m2"))
    return cands


QUOTA = {"set_class": 6, "delete_label": 7, "set_size": 9, "merge": 6, "set_yaw": 2}


def strength(c):
    """Khóa xếp hạng trong cùng một thao tác: tin cậy cao, nhiều hộp, (merge) sai số nhỏ."""
    return (-c["conf"], -c["rows"], c.get("err", 0.0))


def load_manual():
    """Dòng đã xác nhận tay (local/xac_nhan_tay.csv: op,seq,track,a1,a2,a3,a4,bang_chung).
    Được đặt trước và chiếm track của chúng, nên ứng viên tự động xung đột bị loại."""
    path = OUT / "xac_nhan_tay.csv"
    if not path.exists():
        return []
    out = []
    for r in csv.DictReader(open(path, encoding="utf-8-sig")):
        c = {k: r.get(k, "") for k in ("op", "seq", "a2", "a3", "a4")}
        c.update(track=int(r["track"]), a1=int(r["a1"]) if r["op"] == "merge" else r["a1"],
                 conf=3, rows=0, ev="[xác nhận tay] " + r.get("bang_chung", ""))
        out.append(c)
    return out


def pick(cands, manual=()):
    """Chọn <= 30 dòng theo hạn mức từng thao tác rồi lấp chỗ trống; mỗi track một thao tác
    (trừ set_yaw); bỏ nhãn ma chỉ 1 frame; split để cuối."""
    order = {"delete_label": 0, "set_class": 1, "set_size": 2, "merge": 3, "set_yaw": 4, "split": 5}
    pool = [c for c in cands if not (c["op"] == "delete_label" and c["rows"] < 2) and c["op"] != "split"]
    used, chosen = set(), []

    def take(c):
        keys = {(c["seq"], c["track"])} | ({(c["seq"], c["a1"])} if c["op"] == "merge" else set())
        if keys & used or c in chosen:
            return False
        chosen.append(c)
        if c["op"] != "set_yaw":
            used.update(keys)
        return True

    for c in manual:
        take(c)
    for op, q in QUOTA.items():
        k = 0
        for c in sorted((c for c in pool if c["op"] == op and c["conf"] == 2), key=strength):
            if k >= q or len(chosen) >= MAX_FIX:
                break
            k += take(c)
    for c in sorted(pool, key=lambda c: (-c["conf"], -c["rows"], order[c["op"]])):
        if len(chosen) >= MAX_FIX:
            break
        take(c)
    chosen.sort(key=lambda c: (c["op"] == "split", order[c["op"]], c["seq"], c["track"]))
    return chosen


def main():
    OUT.mkdir(exist_ok=True)
    allc = []
    for s in SEQS:
        allc += check_seq(load_seq(s))
    manual = load_manual()
    chosen = pick(allc, manual)
    cols = ["op", "seq", "track", "a1", "a2", "a3", "a4"]
    with open(OUT / "ung_vien_sua_nhan.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(cols + ["do_tin_cay", "so_hop_anh_huong", "chon_vao_nhap", "bang_chung"])
        for c in sorted(allc, key=lambda c: (c["seq"], c["track"], c["op"])):
            w.writerow([c.get(k, "") for k in cols] + [c["conf"], c["rows"], "x" if c in chosen else "", c["ev"]])
    with open(OUT / "fixes_draft.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(cols)
        for c in chosen:
            w.writerow([c.get(k, "") for k in cols])
    with open(OUT / "fixes_draft_bang_chung.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["dong"] + cols + ["bang_chung"])
        for i, c in enumerate(chosen, 1):
            w.writerow([i] + [c.get(k, "") for k in cols] + [c["ev"]])
    with open(OUT / "can_cu_sua_nhan.md", "w", encoding="utf-8") as f:
        f.write("| Dòng | Thao tác | Sequence · track | Căn cứ LiDAR (số) | Đã xác nhận trên BEV |\n")
        f.write("| --- | --- | --- | --- | --- |\n")
        for i, c in enumerate(chosen, 1):
            f.write(f"| {i} | {c['op']} | {c['seq'][-2:]} · {c['track']} | {c['ev']} | ☐ |\n")
    print("Ứng viên theo thao tác:", dict(Counter(c["op"] for c in allc)))
    print("Theo sequence:", dict(Counter(c["seq"] for c in allc)))
    print("Dòng xác nhận tay:", len(manual))
    print("Bản nháp fixes:", len(chosen), "dòng", dict(Counter(c["op"] for c in chosen)))
    print(f"Đã ghi {OUT / 'ung_vien_sua_nhan.csv'}, {OUT / 'fixes_draft.csv'}, {OUT / 'fixes_draft_bang_chung.csv'}")


if __name__ == "__main__":
    main()
