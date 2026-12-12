# Quyết định cho 6 batch · Nhóm NHOM79

Seed QC: `random.seed("NHOM79")` · lệnh: `python scripts/qc_sample.py draw data --group NHOM79 --fixed ket-qua --out ket-qua/qc.csv` · số box: 60 (lo1 12, lo2 10, lo3 8, lo4 9, lo5 12, lo6 9)

**Bản nháp, chưa chốt.** Cột quyết định lấy từ `batch_report_sau_sua.json`. Cột đếm lỗi lấy từ `qc.csv` tại thời điểm viết: mới có 17/60 dòng được điền (P1, lo5 và lo6). lo1 đến lo4 chưa ai QC. Điền xong thì chạy `python scripts/qc_sample.py summary ket-qua/qc.csv --data data --fixed ket-qua` và cập nhật lại bảng này.

| Batch | Quyết định | Lỗi hàng loạt | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---|---:|---|---|
| lo1 | Release (tạm, chờ QC) | L-XY (Car), đã sửa | chưa QC (0/12 dòng) | chưa QC | — | Car dịch khớp (−0,40; +0,30) → (−0,05; 0,00) m sau `--dx -0.32 --dy 0.34` (142 Car); cờ L-XY mất. Còn L-Z Cyclist 0,209 m (sát ngưỡng 0,20 m) |
| lo2 | Release (tạm, chờ QC) | không xác nhận được lỗi cả lô; cờ L-SIZE Cyclist coi là lỗi lẻ | chưa QC (0/10 dòng) | chưa QC | — | Còn cờ L-SIZE Cyclist (53% trong Bảng 4.3 so với 96%, n=30) nhưng Car đúng cỡ VF (4,39 × 1,83 × 1,56 m), đáy Car −1,75 m. Thử co giãn Cyclist trên bản sao tạm làm tỉ lệ trong Bảng 4.3 giảm 53% → 47%, nên không có hệ số sửa chung; không tạo `lo2_fixed.json` (`final_file` = ""). Lô khác nguồn 5 lô kia nên so chéo kém tin cậy. Chỉ mở 4 box Cyclist |
| lo3 | Release (tạm, chờ QC) | L-YAW (Cyclist), đã sửa | chưa QC (0/8 dòng) | chưa QC | — | Cyclist ngược 41% (n=17) → 18% (n=17); cờ L-YAW mất ở `batch_report_sau_sua.json` |
| lo4 | Release (tạm, chờ QC) | L-SIZE (Car), đã sửa | chưa QC (0/9 dòng) | chưa QC | — | Car 3,54 × 1,49 × 1,27 → 4,04 × 1,72 × 1,50 m, `--scale-l 1.14 --scale-w 1.16 --scale-h 1.18 --keep-base`; cờ L-SIZE và L-XY mất. Còn L-Z Cyclist 0,213 m (sát ngưỡng) |
| lo5 | **Chưa chốt: Release hay Rework tùy xác minh E6** | không có (L-NONE trước và sau) | 8 (E6) trên 9 dòng đã điền | 0 | nếu Rework: model (cần `root_cause`) | P1 ghi E6 ("box giả") ở 8/9 box, `summary` gợi ý Rework (89% > 30%). Nhưng script báo lô sạch, và 8 box đó có 7–64 điểm LiDAR trong box (chỉ `s01f18 p27` có 7 điểm). Chưa phân biệt được box ma thật với việc mở nhầm box |
| lo6 | **Chưa chốt: Release hay Rework tùy xác minh E6** | L-Z (mọi class), đã sửa | 4 (E6) trên 8 dòng đã điền | 0 | nếu Rework: model hoặc quy trình (cần `root_cause`) | Car đáy −1,23 → −1,74 m, cách đất 0,52 → 0,02 m với `dz −0.45`; cờ L-Z mất. P1 ghi E6 ở 4/8 box (50%), `summary` gợi ý Rework; 4 box này có 45–260 điểm trong box. Còn L-YAW 0,33 (n=15, sát ngưỡng) |

Luật quyết định nhóm dùng: **giữ luật trong README** (quyết định áp cho lô sau sửa, ghi ở `final_file`). Cụ thể: (1) lô nào `batch_report_sau_sua.json` không còn cờ trên class có đủ box và QC không thấy một mã lỗi nào lặp trên hơn 30% mẫu thì **Release**, các lỗi lẻ ghi vào phiếu lỗi; (2) cờ chỉ dựa trên vài box hoặc sát ngưỡng với mẫu nhỏ thì nhóm theo dõi bằng QC; nếu QC của lô đó thấy một mã lặp trên hơn 30% mẫu thì chuyển sang Rework, nếu bằng chứng vẫn mơ hồ thì Hold; (3) lô ghi Hold hoặc Rework phải có nguyên nhân gốc trong `diagnosis.json`; (4) phép sửa làm chỉ số xấu đi thì hoàn tác và xét lại, như với lo2. **Điểm khác README:** README xếp "bằng chứng mơ hồ" vào Hold; với lo2 nhóm chọn Release vì cờ chỉ ở một class (Cyclist, n=30) trong khi Car đúng cỡ, không có phép sửa chung nào cải thiện được; nếu QC của lo2 thấy một mã lỗi lặp trên hơn 30% mẫu thì đổi sang Rework.

**Số box QC thực tế:** 60 box trong bán kính 50 m, mỗi lô ít nhất 8, seed `NHOM79`.
