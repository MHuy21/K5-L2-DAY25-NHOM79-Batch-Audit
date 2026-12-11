# TK-2 · lo4: box Car bị co nhỏ đồng loạt cả 3 chiều

- **Mã:** TK-2
- **Batch:** lo4
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** L-SIZE
- **Hiện tượng:** trung vị kích thước Car ở `lo4` là 3,54 × 1,49 × 1,27 m (n=135), nhỏ hơn 12–15% so với các lô còn lại (tỉ lệ 0,875 / 0,856 / 0,847), khiến 0% box Car nằm trong Bảng 4.3 (các lô khác đạt 51–69%).
- **Bằng chứng:** `batch_report.json` (`lo4`, `batch_rule_size`); `flags.csv`: 48 cờ E3 trên Car ở `lo4` (so với 0–1 cờ ở các lô PointPillars khác). Hiện tượng lặp đều trên cả 6 frame (`s02f06`: 3,43 × 1,46 × 1,27 m; `s02f27`: 3,45 × 1,49 × 1,27 m; `s03f52`: 3,44 × 1,47 × 1,28 m; `s04f07`: 3,47 × 1,48 × 1,29 m; `s04f27`: 3,73 × 1,53 × 1,26 m; `s05f09`: 3,65 × 1,52 × 1,29 m). Độ co nhỏ cũng kéo lệch tâm khớp điểm ngang (`fit_dx = -0,3 m`, `fit_dy = -0,1 m`).
- **Ví dụ:** `s05f09 p1` (`pp_id` 949, 2,43 × 1,46 × 1,25 m); `s03f52 p27` (`pp_id` 188, 2,86 × 1,40 × 1,18 m); `s02f06 p33` (`pp_id` 772, 2,88 × 1,42 × 1,20 m).
- **Tác động:** toàn bộ 135 box Car trong `lo4`. Nếu Release bản gốc, kích thước xe bị ước lượng nhỏ hơn thực tế ~15%, làm sai lệch ước lượng khoảng cách an toàn và IoU 3D khi huấn luyện lại.
- **Đề nghị:** kiểm tra lại hệ số quy đổi kích thước (scale/anchor Car) trong pipeline suy luận hoặc hậu xử lý của lô này; thêm cổng kiểm tra tỉ lệ Car đạt Bảng 4.3 trước khi phát hành lô.
- **Đã làm:** `lo4_fixed.json` co giãn toàn bộ 135 box Car với `--scale-l 1.14 --scale-w 1.16 --scale-h 1.18 --keep-base`; sau sửa trung vị Car về 4,04 × 1,72 × 1,50 m (50% đạt Bảng 4.3), xóa sạch cả hai cờ `L-SIZE` và `L-XY` (`fit_dx = 0,0`, `fit_dy = 0,0`).
