# Quyết định cho 6 lô · NHOM79

Mẫu QC được rút bằng `random.seed("NHOM79")` trên các file cuối trong `ket-qua/`. Đã chấm 60/60 box hợp lệ trong 50 m: lo1 12, lo2 10, lo3 8, lo4 9, lo5 12, lo6 9. Quyết định áp dụng cho **file sau sửa** ghi ở `diagnosis.json`. P1 đã xác nhận trực quan các box E6 của lo5 và lo6 trong CVAT; đây là bằng chứng mạnh hơn cờ script L-*.

| Lô | Quyết định | Lỗi cả lô ban đầu và phép sửa giữ lại | QC sau sửa | Lý do |
|---|---|---|---|---|
| lo1 | **Release** | L-XY Car; dịch 142 Car dx −0,32 m, dy +0,34 m. Fit từ (−0,40; +0,30) về (−0,05; 0,00) m | 12 box, E2 chính 3/12, không mã lỗi chính nào >30% | L-XY biến mất. Cờ L-Z Cyclist còn +0,209 m, sát ngưỡng 0,20 m và chưa thấy lỗi lặp rõ trong QC; ghi theo dõi |
| lo2 | **Release** | Cờ L-SIZE Cyclist chưa xác nhận thành lỗi cả lô; giữ bản gốc | 10 box, E3 chính 2/10 | Thử co giãn làm tỉ lệ đúng Bảng 4.3 giảm 53% xuống 47%; không có phép sửa chung cải thiện. Car phù hợp cỡ tham chiếu |
| lo3 | **Release** | L-YAW Cyclist; xoay 38 box 180° | 8 box, E6 chính 1/8 | Tỉ lệ quay ngược Car gần nhất giảm 41% xuống 18% trên 17 cặp; P1 xác minh 2 box khác đều OK |
| lo4 | **Release** | L-SIZE Car; co giãn 135 box với hệ số 1,14/1,16/1,18 và giữ đáy | 9 box, lỗi chính rải rác 2/9 | Trung vị Car từ 3,54 × 1,49 × 1,27 thành 4,04 × 1,72 × 1,50 m; cả cờ L-SIZE và L-XY biến mất; P1 xác minh 2 box khác đều OK |
| lo5 | **Rework** | Không có cờ L-*; giữ bản gốc | E6 chính 8/12, tức 66,7%, ở nhiều frame | P1 xác nhận trực quan box ma; lỗi lặp sau khi giữ bản gốc, vượt ngưỡng 30% của quy tắc QC. Nguyên nhân gốc nghi model |
| lo6 | **Rework** | L-Z cả lô đã sửa bằng dz −0,45 m và rà tay | Không còn E2 trong 9 box QC, nhưng E6 chính 4/9, tức 44,4% | Đáy Car cách đất giảm +0,52 xuống +0,016 m; lỗi cao đã hết ở mức cả lô. P1 xác nhận trực quan E6 còn lặp. L-Z gốc nghi quy trình, E6 còn lại nghi model |

Cờ L-Z Cyclist lo4 còn +0,213 m và L-YAW Cyclist lo6 còn 33% trên 15 cặp, đều gần ngưỡng; không dùng riêng các cờ này để kết luận Rework. Với lo5/lo6, Rework dựa vào E6 được xác nhận trực quan và tần suất QC. Sai sót về ngân sách: riêng P1 đã mở 200 box T4 (lo6 192, lo5 4, lo3 2, lo4 2), vượt ngân sách nhóm 160 lượt; tổng nhóm còn chờ nhật ký P2/P3.

Bằng chứng: `batch_report.json`, `batch_report_sau_sua.json`, `qc.csv`, `fix_log.csv`, `audit_log.csv`, `diagnosis.json`, và TK-1 đến TK-4. Mẫu QC không chứng minh được mọi lỗi E5 hoặc E8; đội model cần xử lý các box ma trước khi phát hành lo5/lo6.