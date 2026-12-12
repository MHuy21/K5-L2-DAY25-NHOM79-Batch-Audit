# TK-4 · lo5 và lo6: box ma E6 còn lặp sau sửa

- **Mã:** TK-4
- **Batch:** lo5, lo6
- **Mức:** chinh
- **Trạng thái:** mở
- **Kiểu:** E6 lặp trong mẫu QC; không gán mã L-* khi script chưa đo được lỗi cả lô này.
- **Hiện tượng:** QC trên file cuối phát hiện 8/12 box lo5 (66,7%) và 4/9 box lo6 (44,4%) là box ma E6. P1 xác nhận trực quan trong CVAT. Lo5 được giữ bản gốc vì `batch_report_sau_sua.json` ghi L-NONE; lo6 đã hạ L-Z và rà tay nhưng vẫn còn E6.
- **Ví dụ:** lo5 `s01f18 p27` (Car, pp_id 380), `s01f40 p13` (Cyclist, pp_id 887); lo6 `s01f43 p21` (Car, pp_id 439), `s02f34 p7` (Car, pp_id 49). Mã box trong mẫu sau sửa được kiểm bằng `lot_sha256` của `qc.csv`.
- **Bằng chứng:** `ket-qua/qc.csv` đủ 60/60 box, lo5 12 và lo6 9; `scripts/qc_sample.py summary` gợi ý Rework cho cả hai vì E6 lặp trên 30%. `batch_report_sau_sua.json` cho thấy lo5 L-NONE và lo6 đã hết L-Z nhưng còn cờ L-YAW yếu (33% trên 15 cặp). Không dùng cờ L-YAW để kết luận E6.
- **Tác động:** file cuối của lo5/lo6 chưa thể Release; các box ma có thể đưa nhãn sai vào huấn luyện sau.
- **Nguyên nhân nghi ngờ:** model/hậu xử lý sinh box trên vật không phù hợp. Chưa có đủ bằng chứng để tách riêng nguồn gây E6 của hai lô.
- **Đề nghị:** rà lại box ma ở hai lô, bỏ box sai, rút QC mới trên file cuối; thêm phép kiểm E6 dựa trên mẫu ngẫu nhiên và camera trước khi phát hành.
