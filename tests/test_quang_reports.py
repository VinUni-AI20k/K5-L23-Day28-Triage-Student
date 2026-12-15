"""Kiểm tính toán trên dữ liệu giả lập, không sử dụng dữ liệu lab."""
import numpy as np
import pytest

from scripts.quang_reports import aggregate, delta, main, metrics_report, ratio, slice_masks, slices_report, weighted
from evalkit.core import summarize


def item(name="sequence_01", hit=(True, False, True, False)):
    seq = {
        "name": name, "n_frames": 60, "gaps": [30],
        "labels": {
            "frame": np.array([0, 20, 30, 59]),
            "id": np.array([1, 2, 3, 4]),
            "cls": np.array([1, 4, 5, 2]),
            "box": np.array([[x, 0, 0, 4, 2, 1.5, 0] for x in (0, 10, 30, 9)]),
        },
        "preds": {"id": np.array([11, 12, 13, 14])},
        "support": {("label", 0, 1): (0, 0), ("label", 20, 2): (7, 10), ("label", 30, 3): (8, 30)},
    }
    seq["preds"].update({k: seq["labels"][k].copy() for k in ("frame", "box", "cls")})
    seq["preds"]["score"] = np.ones(4)
    seq["pred_src"] = "pred"
    matched = np.array([i if h else -1 for i, h in enumerate(hit)])
    return seq, {"lab_match": matched, "pred_match": matched.copy(),
                 "pair_iou": np.array([1 if h else np.nan for h in hit])}


def test_slice_boundaries_missing_support_and_gap_zero():
    seq, _ = item()
    masks = slice_masks(seq)
    assert masks["Khoảng cách [0,10) m"].tolist() == [True, False, False, True]
    assert masks["Khoảng cách [10,30) m"].tolist() == [False, True, False, False]
    assert masks["Khoảng cách ≥30 m"].tolist() == [False, False, True, False]
    assert masks["LiDAR <8 điểm"].tolist() == [True, True, False, False]
    assert masks["LiDAR ≥8 điểm"].tolist() == [False, False, True, False]
    assert masks["Thiếu support nhãn"].tolist() == [False, False, False, True]
    assert masks["Đầu sequence"].tolist() == [True, False, False, False]
    assert masks["Giữa sequence"].tolist() == [False, True, True, False]
    assert masks["Gần khoảng đứt ±2 frame"].tolist() == [False, False, True, False]
    seq["gaps"] = []
    assert not slice_masks(seq)["Gần khoảng đứt ±2 frame"].any()


def test_pooled_counts_and_weighted_recall_use_gt_denominators():
    first = item()
    seq, matches = item("sequence_02", (True, True, True, True))
    # Một sequence có ít hộp hơn: trung bình tỉ lệ 0,5 và 1 là sai.
    seq["labels"] = {k: v[:1] for k, v in seq["labels"].items()}
    matches["lab_match"] = matches["lab_match"][:1]
    rows = [first, (seq, matches)]
    assert aggregate(rows)["Tất cả"] == [3, 5]
    weights = {1: 1, 2: 1, 3: 1, 4: 2, 5: 2}
    assert weighted([first], weights) == (3, 6)
    assert delta((3, 5), (2, 5)) == pytest.approx(-20)
    assert delta((0, 0), (0, 0)) is None
    assert ratio(0, 0).startswith("N/A")


def test_report_rendering_with_both_versions_and_all_sequences():
    items = {"v1": [item(f"sequence_0{i}", (True, True, True, False)) for i in range(1, 6)],
             "v2": [item(f"sequence_0{i}") for i in range(1, 6)]}
    published = {"versions": {v: {"pooled": summarize(rows)} for v, rows in items.items()}}
    metrics = metrics_report(items, published, "synthetic test only")
    slices = slices_report(items, "synthetic test only")
    assert "75.00% (15/20)" in metrics
    assert "50.00% (10/20)" in metrics
    assert "IoU 0,5" in metrics
    assert "N/A (0/0" in slices  # class 3 không có mẫu
    assert "1,1,1,2,2" in slices
    assert "-25.00" in slices
    assert "Ít mẫu (<30)" in slices


def test_missing_pack_does_not_create_reports(tmp_path, capsys):
    out = tmp_path / "output"
    with pytest.raises(SystemExit) as exc:
        main(["--pack", str(tmp_path / "missing"), "--out", str(out)])
    assert exc.value.code == 1
    assert not out.exists()
    assert "Chưa thể tạo báo cáo" in capsys.readouterr().err


def test_existing_report_is_not_overwritten(tmp_path):
    existing = tmp_path / "metrics_repro.md"
    existing.write_text("Bản đã rà", encoding="utf-8")
    with pytest.raises(SystemExit) as exc:
        main(["--out", str(tmp_path)])
    assert exc.value.code == 2
    assert existing.read_text(encoding="utf-8") == "Bản đã rà"
