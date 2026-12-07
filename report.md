# Báo cáo Day 21 · DMS · nhóm g03

Guideline `dms-lab-v1.1` · 3 clip tổng hợp (g03-c1, c2, c3; mỗi clip 480 frame, 30 fps) · 12 ảnh landmark
(9 tổng hợp + 3 LaPa) · 9 event ở lượt before, 5 event ở lượt after.

## 1. Ca khó

| Clip | Vị trí | Ca | Cách xử lý theo guideline | Kết luận review |
|---|---|---|---|---|
| c1 | yawn 126–154 | Ngáp dài 29 frame, thiếu 1 frame so với ngưỡng 30 | Đếm lại biên: n = end − start + 1; nếu mồm vẫn `yawn` ở 155 thì kéo event, nếu không thì event = `false` | Frame 155 đã ngậm. `yawn_event=false`. Đã sửa |
| c1 | eyes_closed 17–33 | Trang bắt đầu `closed` ở frame 30; ảnh frame 17 là `half`, 18–33 nhắm kín (16 frame) | `> 0,5 s` là ≥ 16 frame. Kéo state đúng ảnh rồi bật event | `eye=half` ở 17, `closed` ở 18–33, `eyes_closed_event=true` ở 18–33. Đã sửa trên exports/after |
| c1 | eyes_closed 71–85 | 15 frame = đúng 0,5 s, chưa đủ "> 0,5 s" | Giữ `eye=closed`, event = `false` | Đã sửa |
| c1r | ảnh LaPa | Box mặt đang `role=passenger` | Mặt được giao phải là `driver` | Đổi `role=driver`. `face_uid` giữ `g03-c1-drv` |
| c2 | phone 10–29 | `phone_event=true` 20 frame nhưng `gaze=road` | Chỉ gán `phone` khi nhìn điện thoại; dưới 30 frame thì event = `false` | `phone_event=false`. Một lỗi gốc với `EVENT_STATE_CONFLICT`. Đã sửa |
| c2 | frame 350–358 | `eye=half` hoặc `closed` trong khi hai mắt `open` | `eye` là gộp của hai mắt → `open` | Đã sửa |
| c2r | ảnh LaPa (kính râm) | 7 skeleton không cùng group với box `face` | Group box + 7 cụm; điểm khuất hoàn toàn + lý do | `group_id=1`. Bốn cụm mắt và lông mày `outside` + `sunglasses`. Đã sửa |
| c3 | eyes_closed 472–479 | Nhắm mắt chạm cuối clip, 8 frame | Giữ `true` + `review_reason=partial_event`; công cụ ghi `pending` | Giữ nguyên. `false_positive` |
| c3 | `f00178` | Tay che mắt trái, 0 điểm visible | Ước lượng `occluded` khi còn căn cứ (mí và mắt kia) | Giữ 8 điểm `mattrai` occluded. `false_positive` |
| c3r | ảnh LaPa (há miệng) | Viền môi trong tách xa viền ngoài | Đủ 50 điểm `visible` | Không bị cờ |

Nhận xét chung: 7/14 cờ before là `EVENT_DURATION`. Nhóm hay sai ở ngưỡng (15 frame, 29 frame) và ở việc bật event khi bằng chứng chưa đủ dài.
Trên landmark, lỗi chủ yếu là quên Group. Ca che khuất trên c3 (kính râm `f00233`, khẩu trang `f00319`) không bị cờ.
Điểm lông mày đặt trên mép trên lông mày.

## 2. Số liệu trước / sau

Cờ tự động theo luật (`reports/before/summary.json`, `reports/after/summary.json`):

| Luật | before | after |
|---|---:|---:|
| `EVENT_DURATION` | 7 (5 error, 2 review) | 2 review |
| `BAD_GROUP` | 2 | 0 |
| `EVENT_STATE_CONFLICT` | 1 | 0 |
| `EYE_AGGREGATE_MISMATCH` | 1 | 0 |
| `MISSING_DRIVER` | 1 | 0 |
| `UNKNOWN_NO_REASON` | 1 (review) | 0 |
| `VISIBILITY_MIN` | 1 (review) | 1 review |
| **Tổng (blocker / error / review)** | **14 (0 / 10 / 4)** | **3 (0 / 0 / 3)** |

Theo cờ before: c1 6 + c1r 1, c2 4 + c2r 1, c3 2. Ba cờ after còn lại là hai `eyes_closed` chạm cuối c1 và c3, và `mattrai` trên `g03-c3_f00178.png`. Cả ba đã ghi `false_positive`.

Tỉ lệ lỗi đã xác nhận theo tầng. Mẫu số lấy từ `units_checked` của từng lượt, không cộng chéo tầng:

| Tầng | Mẫu số before | Lỗi xác nhận before | Tỉ lệ before | Mẫu số after | Lỗi xác nhận after | Tỉ lệ after |
|---|---:|---:|---:|---:|---:|---:|
| Frame state (`state_frames_visible`) | 1429 | 1 | 0,07% | 1429 | 0 | 0 |
| Điểm landmark (`landmark_points`) | 600 | 2 | 0,33% | 600 | 0 | 0 |
| Event (`events`) | 9 | 1 | 11,1% | 5 | 0 | 0 |

Mẫu số event after giảm từ 9 xuống 5 vì các đoạn ngắn hơn ngưỡng đã chuyển thành `false`. Thêm một event dương: nháy mắt c1 frame 18–33.

Quyết định QC (`qc/qc_summary.json`): before = Hold, after = Release. Before còn lỗi critical chưa xử và chưa có bản đối chiếu đã phân xử. After mọi tầng 0%, review xong, và lệch c1 giữa Trang và Tuấn đã phân xử.

## 3. Đồng thuận và phân xử

Overlap chỉ có c1, Trang (`work/after`) đối Tuấn (`work/overlap`), `compare --intersect`.

| Tầng | Chỉ số | Giá trị |
|---|---|---|
| State | agreement / kappa của `eye`, `gaze` | `eye` 0,996 / 0,985. `gaze` 0,742 / 0. `frame_error_rate` 0,3125 trên 480 frame, gần hết do `gaze` |
| Event | pairs, start_err, end_err, FP / FN | 1 cặp `eyes_closed` ref 18–33, pred 20–33, tIoU 0,875, start_err 2, end_err 0. FP 4, FN 0. Một event `pending` mỗi bên bị loại |
| Landmark | point_error_rate, status_confusion | 0,02 (3/150). `visible→visible` 150. Cả 3 điểm nằm trên mặt `g03-c1` frame 191 |

Ca phân xử:

1. Nháy mắt c1 frame 17–33. Trang để `open` tới frame 29 rồi `closed` ở 30–33. Ảnh: frame 16 mở, 17 hé (`half`), 18–33 nhắm, 34 hé. 16 frame nên event = `true`. Đã sửa exports/after của Trang. Tuấn đánh dấu 20–33, lệch đầu 2 frame, trong dung sai 3 frame. Không sửa bản -r2.
2. Tuấn bật `eyes_closed` ở 75–85 (11 frame) và frame 240 (1 frame). Cả hai ngắn hơn 16 frame. Trang để event = `false` và giữ `eye=closed` ở 71–85. Giữ bản Trang.
3. Ngáp c1. Trang: miệng `yawn` liên tục 126–154 (29 frame), frame 155 đã ngậm, `yawn_event=false`. Tuấn tách thành hai event `true` 130–140 và 145–154. Cả hai ngắn hơn 30 frame. Giữ bản Trang.
4. `gaze`. Suốt các chỗ lệch, mặt nhìn thẳng và Trang ghi `road`; Tuấn ghi `other` hoặc `unknown` (124 frame). Nháy mắt không đổi hướng nhìn. Giữ `road`.
5. Landmark frame 191 (nháy một mắt). Ba điểm `matphai` lệch hơn 5 px (khoảng 5,5–7 px), cả hai bản đều `visible`. NME 0,0057. Giữ vị trí của Trang.

## 4. Hạn chế

1. Mỗi clip chỉ một người review, và overlap chỉ có ở c1, nên chưa đo được đồng thuận cho c2 và c3.
2. Media là cảnh tổng hợp RGB, không đại diện ảnh NIR trong cabin thật.
3. `check` kiểm cấu trúc và luật, không đo accuracy so với gold. Cờ là đề nghị kiểm tra.
4. Mẫu số event nhỏ (9 event before, 5 event after): đổi một quyết định làm tỉ lệ lỗi event đổi nhiều.
