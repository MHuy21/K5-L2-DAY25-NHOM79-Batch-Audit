# T1 · Chi phí pre-label · NHOM79 (báo cáo phần đã đo)

Frame dự kiến: `s01f21`, không thuộc 6 lô. P1 đã sinh 19 box PointPillars trong bản `t1_pp.json` lưu ở máy. Bản Day 24 v1 được đối chiếu là `ket-qua/snapshots/r2_L1_K2.csv` trong repo Day 24 của nhóm, commit khóa v1 được ghi tại `ket-qua/decision.md` là `e07b6f2`; frame này có 11 box trong 50 m. Coach chưa cung cấp riêng đầu vào T1, nên đây là phép đo từ bản lưu của nhóm.

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Chi phí (0,3 × xóa + 1 × thêm + 0,5 × sửa) |
|---|---:|---:|---:|---:|---:|
| Pre-label → Day 24 v1 | 9 | 1 | 9 | 1 | 4,2 |
| Pre-label → bản CVAT sau sửa | Chưa có snapshot | | | | Chưa đo |
| Bản CVAT sau sửa → Day 24 v1 | Chưa có snapshot | | | | Chưa đo |

Nếu lấy Day 24 v1 làm **đích tham chiếu**, vẽ lại toàn bộ 11 box tốn 11 đơn vị, còn sửa pre-label để khớp v1 tốn 4,2 đơn vị, tiết kiệm 6,8 đơn vị (61,8%). Đây là ước tính từ hai bản nhãn, **không phải chi phí sửa thực tế trong CVAT**. Nhóm chưa có bản xuất sau khi sửa 10 box đầu, nên chưa thể kết luận việc sửa đã cải thiện so với v1 hay chưa.

Ba box nên kiểm trước vì điểm model cao: `s01f21 p1` Car 0,954; `p2` Car 0,9404; `p3` Car 0,9159. Ba box nên kiểm kỹ vì điểm thấp: `p19` Car 0,4101; `p18` Pedestrian 0,4300; `p17` Cyclist 0,4330. Điểm model chỉ dùng chọn mẫu, chưa đủ để gọi các box này đúng hoặc sai.

Chưa chạy `checks.py` Day 24 vì không có bản dữ liệu VF của frame T1 trong workspace hiện tại. Chưa có ví dụ lỗi script bắt được hoặc bỏ sót được xác nhận. Để hoàn tất T1 cần tạo task CVAT cho `s01f21`, sửa 10 box đầu, xuất `t1_final.csv`, rồi chạy ba lệnh `prelabel.py cost` và `checks.py` theo hướng dẫn lab.