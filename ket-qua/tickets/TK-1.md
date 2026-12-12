# TK-1 · lo1: box Car lệch tâm đồng loạt trên mặt bằng

- **Mã:** TK-1
- **Batch:** lo1
- **Mức:** chinh
- **Trạng thái:** mở
- **Kiểu:** L-XY
- **Hiện tượng:** toàn bộ Car của `lo1` (n=118 box đủ điểm) lệch tâm so với điểm LiDAR cùng một vector (−0,40; +0,30) m, trong khi 5 lô còn lại là (−0,05; 0,00) m; trung vị sửa tay trên 49 Car là dx −0,32 m, dy +0,34 m, dz 0,00 m, kích thước và yaw không đổi.
- **Bằng chứng:** `batch_report.json` (`lo1`, `batch_rule_xy`: `fit_dx` −0,4, `fit_dy` 0,3, `peers_dx` −0,05, `peers_dy` 0,0; gợi ý dịch dx −0,35, dy +0,3); báo cáo cá nhân P2 mô tả so sánh job CVAT với `data/lo1/prelabel.json` ở 49 Car (nhật ký P2 chưa có trong `audit_log.csv`); hướng lệch giống nhau ở cả 6 frame (`s01f29`, `s01f59`, `s03f21`, `s03f49`, `s04f15`, `s05f39`), dy từ +0,18 đến +0,47 m và dx âm ở hầu hết box (đến −0,56 m); vài box có yaw bị ngược 180° cho dx dương, đó là lỗi E1 lẻ chứ không phải hướng lệch khác. Nhìn từ trên: tâm box lệch sang −x và ra +y so với cụm điểm của xe.
- **Ví dụ:** `s01f29 p2` (pp_id 122: dx −0,39, dy +0,36 m); `s03f21 p7` (pp_id 91: dx −0,29, dy +0,39 m); `s04f15 p1` (pp_id 64: dx −0,36, dy +0,35 m).
- **Tác động:** 142 box Car của `lo1` (65% số box của lô), tâm lệch khoảng 0,47 m, vượt ngưỡng E7 0,3 m. Nếu Release bản gốc, model học sau sẽ đặt Car lệch khoảng nửa mét so với vật; 7 trong 49 box sửa còn quay ngược yaw (lỗi lẻ E1, không phải lỗi cả lô).
- **Đề nghị:** kiểm phép chuyển toạ độ hoặc calib áp sau suy luận cho lô này, vì box lệch đồng loạt theo một vector so với chính điểm LiDAR mà model đã dự đoán trên đó (model tự gây ra thì box sẽ đi theo điểm); thêm kiểm tra độ dịch khớp điểm theo lô trước khi phát hành.
- **Đã làm:** `lo1_fixed.json` dịch toàn bộ Car bằng `--class Car --dx -0.32 --dy 0.34`; sau sửa độ dịch khớp về (−0,05; 0,00) m, cờ L-XY của `lo1` mất ở `batch_report_sau_sua.json`. Còn lại, chưa sửa: Cyclist đáy cao hơn mặt đất 0,21 m (sát ngưỡng, xem mục "Chưa xem" của báo cáo lỗi model), một số Car quay ngược yaw lẻ, và box `s03f21 p1` nằm cách xe thu dữ liệu 0,4 m (đúng vị trí xe ta, 568 điểm, kích thước 3,75 × 1,61 × 1,41 m), nghi box ma E6 cần kiểm trong QC.
