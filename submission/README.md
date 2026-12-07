# Bài nộp Day 21 · DMS · nhóm g03

Phiên bản: **CVAT 2.75.0, dms_lab 1.1.0, guideline dms-lab-v1.1.**
Mỗi thành viên gán trên CVAT cục bộ của mình; máy gán c3 chạy CVAT 2.74.1 (`preflight` báo WARN phiên bản, 0 FAIL;
export/import CVAT 1.1 hoạt động bình thường).

Media và ảnh LaPa không nằm trong bài nộp (giấy phép không cho phát lại). Mọi ZIP là annotations-only và đã được làm
sạch `<owner>` bằng `scripts/clean_zip_owner.py` trước khi `normalize`.

## Lệnh đã chạy (theo thứ tự, từ gốc repo)

```bash
# Mỗi annotator, trên máy mình
python -m dms_lab prepare --manifest data/manifests/clips.csv --out data/prepared --seed 21
python -m dms_lab preflight --config config/lab.yaml --cvat on
python -m dms_lab create-tasks --clips c1 --apply              # Trang (c2: Ngân, c3: Hạnh)
python -m dms_lab create-tasks --clips c1 --replica 2 --apply  # Tuấn (bản độc lập)

# Lượt before: mỗi annotator export, làm sạch owner/email, tự kiểm; Hải gom 6 ZIP rồi chạy lại
python -m dms_lab export --out exports/before
python scripts/clean_zip_owner.py exports/before
python -m dms_lab normalize --input exports/before --out work/before
python -m dms_lab check --input work/before --out reports/before

# Review: chép reports/before/issues.csv thành qc/review_log.csv, điền status/reviewer/decision/evidence_ref
# Lượt after: sửa lỗi đã xác nhận trên CVAT, export vào thư mục mới
python -m dms_lab export --out exports/after
python scripts/clean_zip_owner.py exports/after
python -m dms_lab normalize --input exports/after --out work/after
python -m dms_lab check --input work/after --out reports/after

# Overlap c1 (Tuấn) và đồng thuận (Hải)
python -m dms_lab export --replica 2 --out exports/overlap
python scripts/clean_zip_owner.py exports/overlap
python -m dms_lab normalize --input exports/overlap --out work/overlap
python -m dms_lab compare --ref work/after --pred work/overlap --intersect --out qc/agreement.json

# Quyết định QC
python -m dms_lab qc --input qc/qc_input_after.yaml --before qc/qc_input_before.yaml --out qc/qc_summary.json
python -m dms_lab qc --form-template qc/qc_form.csv
```

Kết quả trong bài nộp: `exports/` (before, after, overlap), `normalized/` (từ `exports/after`), `qc/before`, `qc/after`,
`qc/review_log.csv`, `qc/agreement.json`, `qc/qc_form.csv`, `qc/qc_summary.json`, `report.md`.

## Đóng góp

| Thành viên | MSSV | Vai trò | Đóng góp |
| --- | --- | --- | --- |
| Hoàng Minh Hải | 2A202603275 | Data engineer/QC | Gom export, chạy normalize/check/compare/qc, phân xử c1, nộp bài |
| Tạ Ngọc Huyền Trang | 2A202603251 | Annotator c1 | Gán c1 + landmark c1, sửa flag c1 |
| Lâm Hoài Kim Ngân | 2A202603305 | Annotator c2, reviewer | Gán c2, review flag, điền review log |
| Nguyễn Thị Hồng Hạnh | 2A202603272 | Annotator c3, report | Gán c3, viết README và report |
| Đặng Gia Tuấn | 2A202603067 | Annotator độc lập | Gán c1-r2, soạn YAML và phiếu QC |
