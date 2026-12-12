# TK-3 · lo6: box bay cao hơn mặt đường ở cả lô

- **Mã:** TK-3
- **Batch:** lo6
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** L-Z
- **Hiện tượng:** trung vị đáy Car là −1,23 m so với tham chiếu −1,74 m, cao hơn mặt đất quanh box 0,52 m (n=128); 5 lô còn lại chỉ 0,05–0,14 m.
- **Bằng chứng:** `batch_report.json` (lo6, `batch_rule_base`); `flags.csv`: 135 trên 192 box bị cờ E2; bản so sánh CVAT cục bộ của P1: 50 box hạ tay trong CVAT có trung vị −0,449 m, tương tự ở Car (42 box) và Cyclist (8 box). Độ hở đều ở cả 6 frame (0,47–0,63 m).
- **Ví dụ:** s01f43 p11 (pp_id 81, hạ 0,43 m); s01f56 p3 (pp_id 336, hạ 0,42 m); s03f57 p4 (pp_id 846, hạ 0,49 m).
- **Tác động:** mọi class trong lô. Nếu Release bản gốc, model học sau sẽ đặt box cao hơn mặt đường khoảng nửa mét.
- **Đề nghị:** kiểm phép chuyển toạ độ và độ cao lắp cảm biến dùng khi tạo pre-label cho lô này; thêm kiểm tra đáy box so với mặt đất trước khi phát hành lô.
- **Đã làm:** `lo6_fixed.json` dịch cả lô `dz -0.45`; sau sửa đáy Car −1,74 m, cách đất 0,02 m, số cờ E2 còn 55 (lỗi lẻ, chưa sửa hết).
