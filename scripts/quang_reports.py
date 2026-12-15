"""T2–T3: tính tại máy, chỉ xuất Markdown chứa số liệu tổng hợp."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import subprocess
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from check_setup import check_pack
from evalkit.core import SEQS, count_seq, load_seq, match_all, summarize
from evalkit.episodes import build_episodes


def ratio(a, b):
    return f"{100 * a / b:.2f}% ({a:g}/{b:g})" if b else "N/A (0/0; không có mẫu)"


def delta(a, b):
    """a và b là cặp TP/GT; kết quả v2 trừ v1 theo điểm phần trăm."""
    return 100 * (b[0] / b[1] - a[0] / a[1]) if a[1] and b[1] else None


def slice_masks(seq):
    labels = seq["labels"]
    frame, cls = labels["frame"], labels["cls"]
    dist = np.hypot(labels["box"][:, 0], labels["box"][:, 1])
    points = np.array([
        seq["support"].get(("label", int(f), int(t)), (np.nan, np.nan))[0]
        for f, t in zip(frame, labels["id"])
    ], dtype=float)
    near = np.zeros(len(frame), dtype=bool)
    for gap in seq["gaps"]:
        near |= np.abs(frame - gap) <= 2
    n = seq["n_frames"]
    masks = {
        "Tất cả": np.ones(len(frame), dtype=bool),
        "Khoảng cách [0,10) m": dist < 10,
        "Khoảng cách [10,30) m": (dist >= 10) & (dist < 30),
        "Khoảng cách ≥30 m": dist >= 30,
        **{f"Class {k}": cls == k for k in range(1, 6)},
        "LiDAR <8 điểm": points < 8,
        "LiDAR ≥8 điểm": points >= 8,
        "Thiếu support nhãn": np.isnan(points),
        "Đầu sequence": frame < n / 3,
        "Giữa sequence": (frame >= n / 3) & (frame < 2 * n / 3),
        "Cuối sequence": frame >= 2 * n / 3,
        "Gần khoảng đứt ±2 frame": near,
        "Xa khoảng đứt": ~near,
    }
    if not np.isfinite(dist).all() or np.any(np.isinf(points)) or np.any(points < 0):
        raise ValueError("Khoảng cách/số điểm không hợp lệ")
    if not np.isin(cls, range(1, 6)).all():
        raise ValueError("Có class ngoài 1–5; cần xác nhận giao thức trước khi tính trọng số")
    return masks


def aggregate(items):
    """Cộng tử số/mẫu số; không lấy trung bình recall sequence."""
    totals = defaultdict(lambda: [0, 0])
    for seq, matches in items:
        hit = matches["lab_match"] >= 0
        for name, mask in slice_masks(seq).items():
            totals[name][0] += int((hit & mask).sum())
            totals[name][1] += int(mask.sum())
    return dict(totals)


def weighted(items, weights):
    a = b = 0.0
    for seq, matches in items:
        w = np.array([weights[int(k)] for k in seq["labels"]["cls"]])
        a += float(w[matches["lab_match"] >= 0].sum())
        b += float(w.sum())
    return a, b


def metrics_report(items, published, command):
    pooled = {v: summarize(rows) for v, rows in items.items()}
    lines = ["# Tái lập số liệu — Quang · Nhóm 1", "",
             "Báo cáo tính bằng dữ liệu tại máy. Không chứa ảnh, ID hoặc số liệu từng hộp.", "",
             "Lệnh đã chạy:", "", "```text", command, "```", "",
             "## Gộp 5 sequence", "",
             "| Chỉ số | Bản | Công bố | Nhóm đo | Chênh lệch đo − công bố |",
             "| --- | --- | --- | --- | --- |"]
    for key, title in (("recall", "Recall"), ("precision", "Precision"), ("idsw", "IDSW"), ("frag", "Frag")):
        for v in ("v1", "v2"):
            c, pub = pooled[v], published["versions"][v]["pooled"]
            if key in ("recall", "precision"):
                den = "n_gt" if key == "recall" else "n_pred"
                shown = ratio(c["tp"], c[den])
                p = pub[key] if key in pub else pub["tp"] / pub[den]
                diff = f"{100 * (c[key] - p):+.4f} đpt"
                pub_text = f"{100 * p:.2f}%"
            else:
                shown, pub_text = str(c[key]), str(pub[key])
                diff = f"{c[key] - pub[key]:+d} sự kiện"
            lines.append(f"| {title} | {v} | {pub_text} | {shown} | {diff} |")
    for v, rows in items.items():
        lines += ["", f"## Theo sequence ({v})", "",
                  "| Sequence | GT | Pred | TP | Recall | Precision | IDSW | Frag |",
                  "| --- | --- | --- | --- | --- | --- | --- | --- |"]
        for seq, matches in rows:
            c = count_seq(seq, matches)
            lines.append(f"| {seq['name']} | {c['n_gt']} | {c['n_pred']} | {c['tp']} | "
                         f"{ratio(c['tp'], c['n_gt'])} | {ratio(c['tp'], c['n_pred'])} | {c['idsw']} | {c['frag']} |")
    lines += ["", "## Giao thức và kiểm độ nhạy", "",
              "- BEV IoU ≥0,3; khớp tham lam theo IoU, không xét class, không thêm ngưỡng score.",
              "- Gộp bằng tổng TP / tổng GT hoặc tổng Pred; không trung bình tỉ lệ sequence.",
              "- IDSW: pred ID thay đổi giữa hai lần khớp của cùng track nhãn, kể cả qua frame bị bỏ sót.",
              "- Frag: tổng số đoạn dòng nhãn liên tiếp được khớp trừ 1, trên mỗi track từng được khớp.",
              "- Mỗi phép thử dưới đây chỉ thay một yếu tố so với mặc định.", "",
              "| Bản | Giao thức | Recall | Precision | IDSW | Frag |",
              "| --- | --- | --- | --- | --- | --- |"]
    for v, rows in items.items():
        strict = [(seq, match_all(seq, 0.5)) for seq, _ in rows]
        for label, c in (("IoU 0,3 mặc định", pooled[v]),
                         ("IoU 0,5", summarize(strict)),
                         ("IoU 0,3; IDSW chỉ frame liền kề", summarize(rows, True))):
            lines.append(f"| {v} | {label} | {ratio(c['tp'], c['n_gt'])} | {ratio(c['tp'], c['n_pred'])} | {c['idsw']} | {c['frag']} |")
    reproduced = all(
        all(abs(pooled[v][key] - published['versions'][v]['pooled'][key]) <= 0.00005
            for key in ('recall', 'precision')) and
        all(pooled[v][key] == published['versions'][v]['pooled'][key] for key in ('idsw', 'frag'))
        for v in ('v1', 'v2'))
    lines += ["", "## Kết luận tái lập", ""]
    if reproduced:
        lines.append("Recall và precision khớp công bố trong sai số làm tròn 0,005 điểm phần trăm; "
                     "IDSW và Frag khớp chính xác. Chênh lệch nhỏ ở bảng đầu là do độ chính xác số công bố.")
    else:
        lines.append("Còn chênh lệch vượt sai số làm tròn hoặc số đếm chưa khớp. Cần kiểm bảng độ nhạy, "
                     "gói và phiên bản; chưa đủ căn cứ giải thích mọi chênh lệch.")
    a, b = pooled['v1'], pooled['v2']
    lines.append(f"Recall v2−v1 = {100 * (b['recall'] - a['recall']):+.2f} đpt; "
                 f"TP thay đổi {b['tp'] - a['tp']:+d} trên cùng {a['n_gt']} hộp nhãn; "
                 f"IDSW thay đổi {b['idsw'] - a['idsw']:+d}, Frag thay đổi {b['frag'] - a['frag']:+d}.")
    lines.append("Đổi IoU hoặc định nghĩa IDSW làm thay đổi số đo, do đó phải ghi giao thức khi so các bản. "
                 "Mức giảm recall chưa tự xác định nguyên nhân gốc.")
    return "\n".join(lines) + "\n"


def slices_report(items, command):
    counts = {v: aggregate(rows) for v, rows in items.items()}
    lines = ["# Cắt lát và bàn giao số tổng hợp — Quang · Nhóm 1", "",
             "Lệnh đã chạy:", "", "```text", command, "```", "",
             "Khoảng cách = hypot(x,y) của tâm nhãn; điểm LiDAR ghép src=label theo frame và track ID. "
             "Thiếu support được tách riêng, không coi là 0 điểm. Đầu/giữa/cuối chia theo chỉ số frame thành ba phần. "
             "Gần khoảng đứt khi |frame − g| ≤2 với g>0 và ego.T[g]=null; frame 0 không phải khoảng đứt.", "",
             "Các nhóm lát có thể chồng lấp; không cộng mẫu số giữa khoảng cách, class, số điểm và thời gian.", "",
             "| Lát | Recall v1 | Recall v2 | Δ v2−v1 (đpt) | Lưu ý |",
             "| --- | --- | --- | --- | --- |"]
    for name, a in counts["v1"].items():
        b = counts["v2"][name]
        d = delta(a, b)
        shown_delta = f"{d:+.2f}" if d is not None else "N/A"
        lines.append(f"| {name} | {ratio(*a)} | {ratio(*b)} | {shown_delta} | {'Ít mẫu (<30)' if a[1] < 30 else ''} |")
    candidates = [(delta(a, counts["v2"][name]), name) for name, a in counts["v1"].items()
                  if name != "Tất cả" and a[1] >= 30]
    lines += ["", "## Nhận xét từ phép đo", ""]
    if candidates:
        change, name = min(candidates)
        wording = "suy giảm lớn nhất" if change < 0 else "mức tăng nhỏ nhất (không lát nào giảm)"
        lines.append(f"- Trong các lát có ≥30 hộp, **{name}** có {wording}: {change:+.2f} đpt.")
        both_low = min(candidates, key=lambda row: max(
            counts["v1"][row[1]][0] / counts["v1"][row[1]][1],
            counts["v2"][row[1]][0] / counts["v2"][row[1]][1]))[1]
        lines.append(f"- Lát có giá trị max(recall v1, recall v2) thấp nhất: **{both_low}**. "
                     "Hai bản cùng thấp chỉ gợi ý cần kiểm dữ liệu/cảm biến/nhãn; chưa loại trừ lỗi chung của mô hình.")
    else:
        lines.append("- Không có lát đủ ≥30 hộp để xếp hạng ổn định.")
    lines += ["- So gần/xa khoảng đứt và các phần đầu/giữa/cuối ở bảng trên; chênh lệch còn có thể do class, khoảng cách hoặc số điểm khác nhau.",
              "", "## Theo thời gian của từng sequence", "",
              "Số frame hiển thị là chỉ số bắt đầu từ 0. GT và FN là số hộp; lỗi đồng thời đếm track nhãn khác nhau có FN. "
              "Mỗi phiên bản chọn frame có FN cao nhất, hòa thì chọn frame sớm nhất. Đây chỉ là lỗi miss, không bao gồm id/cls/yaw/size/fp.", "",
              "| Sequence | Bản | Phần | Recall |",
              "| --- | --- | --- | --- |"]
    peaks = []
    for v, rows in items.items():
        for seq, matches in rows:
            c = aggregate([(seq, matches)])
            for name in ("Đầu sequence", "Giữa sequence", "Cuối sequence", "Gần khoảng đứt ±2 frame", "Xa khoảng đứt"):
                lines.append(f"| {seq['name']} | {v} | {name} | {ratio(*c[name])} |")
            frame = seq["labels"]["frame"]
            miss = matches["lab_match"] < 0
            n = seq["n_frames"]
            fn = np.bincount(frame[miss], minlength=n)
            gt = np.bincount(frame, minlength=n)
            peak = int(np.argmax(fn))
            tracks = len(set(seq["labels"]["id"][miss & (frame == peak)].tolist()))
            near = any(abs(peak - g) <= 2 for g in seq["gaps"])
            peaks.append(f"| {seq['name']} | {v} | {peak} | {int(fn[peak])}/{int(gt[peak])} | {tracks} | {'Có' if near else 'Không'} |")
    lines += ["", "| Sequence | Bản | Frame FN cao nhất | FN/GT | Track có FN đồng thời | Gần gap ±2 |",
              "| --- | --- | --- | --- | --- | --- |", *peaks,
              "", "## Recall có trọng số — bàn giao cho Hùng", "",
              "Bộ cơ sở dùng trọng số 1 cho mọi class, chưa giả định ý nghĩa/nguy cơ của mã class. "
              "Bộ khảo sát dùng 2 cho class 4–5, 1 cho class 1–3, theo ví dụ guide; chỉ chốt làm trọng số mức độ nghiêm trọng "
              "sau khi nhóm xác nhận ý nghĩa class và lý do ưu tiên. Cả hai bản dùng cùng bộ trọng số.", "",
              "| Bộ trọng số class 1,2,3,4,5 | Bản | TP có trọng số / GT có trọng số | IDSW riêng |",
              "| --- | --- | --- | --- |"]
    changes = []
    for weights in ({1: 1, 2: 1, 3: 1, 4: 1, 5: 1}, {1: 1, 2: 1, 3: 1, 4: 2, 5: 2}):
        pairs = {}
        for v, rows in items.items():
            pairs[v] = weighted(rows, weights)
            lines.append(f"| {','.join(str(weights[k]) for k in range(1, 6))} | {v} | {ratio(*pairs[v])} | {summarize(rows)['idsw']} |")
        changes.append(delta(pairs["v1"], pairs["v2"]))
    if all(d is not None for d in changes):
        lines.append(f"\nΔ recall thường: {changes[0]:+.2f} đpt; Δ recall bộ khảo sát: {changes[1]:+.2f} đpt. "
                     f"Hiệu hai mức thay đổi: {changes[1] - changes[0]:+.2f} đpt.")
    paired = {name: Counter() for name in ('Tất cả', 'Class 5')}
    episode_counts, frame_counts = Counter(), Counter()
    for (seq, a), (_, b) in zip(items['v1'], items['v2']):
        hit_a, hit_b = a['lab_match'] >= 0, b['lab_match'] >= 0
        for name, mask in (('Tất cả', np.ones(len(hit_a), dtype=bool)),
                           ('Class 5', seq['labels']['cls'] == 5)):
            for key, condition in (('both', hit_a & hit_b), ('lost', hit_a & ~hit_b),
                                   ('gained', ~hit_a & hit_b), ('neither', ~hit_a & ~hit_b)):
                paired[name][key] += int((mask & condition).sum())
    for seq, matches in items['v2']:
        for ep in build_episodes(seq, matches):
            episode_counts[ep['type']] += 1
            frame_counts[ep['type']] += ep['n_frames']
    lines += ["", "## Đối chiếu cùng hộp nhãn và frame giữa hai bản", "",
              "| Lát | Cả hai khớp | Chỉ v1 khớp (v2 mất) | Chỉ v2 khớp (v2 thêm) | Cả hai bỏ sót |",
              "| --- | --- | --- | --- | --- |"]
    for name, c in paired.items():
        lines.append(f"| {name} | {c['both']} | {c['lost']} | {c['gained']} | {c['neither']} |")
    total_net = paired['Tất cả']['lost'] - paired['Tất cả']['gained']
    class_net = paired['Class 5']['lost'] - paired['Class 5']['gained']
    if total_net > 0:
        lines.append(f"\nClass 5 đóng góp {class_net}/{total_net} = {100 * class_net / total_net:.2f}% "
                     "mức giảm TP ròng; đây là phân rã theo class, chưa phải phân rã theo nguyên nhân gốc.")
    lines += ["", "## Episode so với lượt frame lỗi (toàn bộ v2, không phải mẫu 40)", "",
              "Lượt frame lỗi đếm theo track và loại lỗi; không phải số frame thời gian duy nhất. "
              "Một frame có thể chứa nhiều track và nhiều loại lỗi.", "",
              "| Loại lỗi | Episode | Lượt frame lỗi |",
              "| --- | --- | --- |"]
    for kind in ('miss', 'fp', 'id', 'cls', 'yaw', 'size'):
        lines.append(f"| {kind} | {episode_counts[kind]} | {frame_counts[kind]} |")
    lines += ["", "Các bảng mô tả phép đo, chưa gán nguyên nhân gốc. Không quy phần suy giảm recall cho MDL/LBL/SNS/PRC "
              "chỉ từ tương quan hoặc tỉ lệ nguyên nhân trong mẫu 40 episode v2."]
    return "\n".join(lines) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pack", type=Path, default=ROOT / "student_pack")
    parser.add_argument("--out", type=Path, default=ROOT / "ket-qua")
    parser.add_argument("--overwrite", action="store_true", help="cho phép thay hai báo cáo đã có")
    args = parser.parse_args(argv)
    targets = [args.out / name for name in ("metrics_repro.md", "slices.md")]
    if not args.overwrite and any(p.exists() for p in targets):
        parser.error("Báo cáo đã tồn tại; rà bản cũ rồi dùng --overwrite nếu muốn thay")
    try:
        check_pack(args.pack)
        published = json.loads((args.pack / "model_report.json").read_text(encoding="utf-8"))
        items = {}
        for v in ("v1", "v2"):
            rows = []
            for name in SEQS:
                seq = load_seq(name, args.pack, v1=v == "v1")
                rows.append((seq, match_all(seq, 0.3)))
            items[v] = rows
        for (a, _), (b, _) in zip(items["v1"], items["v2"]):
            if not all(np.array_equal(a["labels"][k], b["labels"][k]) for k in a["labels"]):
                raise ValueError("Nhãn v1/v2 không đồng nhất")
        command = subprocess.list2cmdline(sys.orig_argv if argv is None else
                                         [sys.executable, str(Path(__file__).resolve()), *argv])
        reports = [metrics_report(items, published, command), slices_report(items, command)]
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(1, f"Chưa thể tạo báo cáo: {exc}\n")
    args.out.mkdir(parents=True, exist_ok=True)
    for path, report in zip(targets, reports):
        path.write_text(report, encoding="utf-8")
        print(f"Đã ghi {path.name} (chỉ số liệu tổng hợp)")


if __name__ == "__main__":
    main()
