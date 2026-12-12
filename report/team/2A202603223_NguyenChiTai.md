# Báo cáo cá nhân · Day 25 · Nguyễn Chí Tài (P3) · NHOM79

- **MSSV:** 2A202603223
- **Họ và tên:** Nguyễn Chí Tài
- **Mã vai:** P3 (T1, nhật ký & ngân sách, sửa `lo3`/`lo4`, phiếu lỗi `TK-2`, QC `lo3`/`lo4`)
- **Lô theo vòng:** vòng 1 đọc báo cáo `lo5`, `lo6` · vòng 2 mở box và sửa `lo3`, `lo4` · vòng 3 xác minh `lo1`, `lo2`

## 1. Phần việc của tôi

| Việc | Kết quả | Tệp |
| --- | --- | --- |
| Điền roster `TEAM.md` | Cập nhật MSSV `2A202603223` và vai trò P3 | `TEAM.md` |
| Vòng 1 · `lo5`, `lo6` | Đọc `batch_report.json` và `flags.csv`: xác nhận `lo5` sạch (`L-NONE`), `lo6` bị `L-Z` rõ (+0,52 m trên Car, 135 cờ E2) và `L-YAW` yếu (37%) | (chat nhóm) |
| Vòng 2 · `lo3`, `lo4` | Sửa `lo3` (`--class Cyclist --dyaw 3.14159265`, 38 box) và `lo4` (`--class Car --scale-l 1.14 --scale-w 1.16 --scale-h 1.18 --keep-base`, 135 box); chạy lại `batch_checks.py` xác nhận sạch cờ | `ket-qua/lo3_fixed.json`, `ket-qua/lo4_fixed.json` |
| Nhật ký sửa | Tổng hợp tham số và số đo trước/sau sửa của cả 4 lô (`lo1`, `lo3`, `lo4`, `lo6`) | `ket-qua/fix_log.csv` |
| T5 · Phiếu lỗi `TK-2` | Lập phiếu lỗi `L-SIZE` cho `lo4` kèm thống kê 6 frame và 3 box ví dụ cụ thể | `ket-qua/tickets/TK-2.md` |
| T6 · QC `lo3`, `lo4` | Chấm đủ 17/17 box (`lo3`: 8/8 → Release, 1 E6 `chinh`; `lo4`: 9/9 → Release, 1 E2 `chinh` + 1 E3 `chinh`) | `ket-qua/qc.csv` |

## 2. Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Đã chuẩn bị bản nhãn Day 24 v1 (`local/day24_v1.csv`, 11 box trên `s01f21` từ `r2_L1_K2.csv`). | Chưa có tệp `t1_pp.json` từ repo Day 14 nên chuyển ưu tiên sang T4–T6 theo mục 5 kế hoạch. | Bổ sung đo `prelabel.py cost` ngay khi có `t1_pp.json`. |
| Lô của tôi ở vòng 1 (`lo5`, `lo6`) | `lo5` không có lỗi cả lô (`L-NONE`); `lo6` bị lỗi `L-Z` rõ rệt toàn lô, còn `L-YAW` yếu cần xem camera. | `lo6`: đáy Car `−1,23 m` (+0,518 m trên đất, n=128), Cyclist +0,555 m (n=59), 135 cờ E2; `lo5`: không vượt ngưỡng cả lô (74 cờ lẻ). | Chuyển đề xuất cho P1 mở box xác nhận, hạ `dz` cho `lo6` và kiểm tra camera cho `L-YAW`. |
| Lô của tôi ở vòng 2 (`lo3`, `lo4`) | `lo3` bị `L-YAW` ở Cyclist (quay ngược 180°); `lo4` bị `L-SIZE` ở Car (co nhỏ 12–15% cả 3 chiều). | `lo3`: 41% (7/17) Cyclist ngược Car, làn phải (`y < −1,5`) Cyclist 0°:180° = 1:9 ngược hẳn Car (25:6). `lo4`: Car `3,54 × 1,49 × 1,27 m` (0% Bảng 4.3) lặp đều cả 6 frame. | Đã sửa `lo3` và `lo4`, xác minh lại bằng `batch_checks.py` và QC 17/17 box đều đạt **Release**. |
| Lô của tôi ở vòng 3 (`lo1`, `lo2`) | `lo1_fixed.json` của P2 khử sạch cờ `L-XY`; `lo2` giữ nguyên không sửa. | `lo1`: 142 Car dịch `dx = −0,32, dy = +0,34` đưa `fit_dx/dy` từ `(−0,40; +0,30)` về `(−0,05; 0,00) m`. `lo2`: Car khớp cỡ VF (`4,39 × 1,83 × 1,56 m`), QC của P2 đạt Release (2/10 lỗi `chinh`). | Theo dõi cờ `L-Z` Cyclist sát ngưỡng ở `lo1` (+0,209 m) và `L-SIZE` Cyclist ở `lo2`. |
| Một cảnh báo của script mà tôi cho là nhầm | `lo4: L-XY` và `lo4: L-Z (Cyclist)` là cảnh báo nhầm. | Chỉ scale kích thước Car ở `lo4` là `fit_dx/dy` tự về `(0,0; 0,0)` (chứng tỏ `L-XY` do box nhỏ kéo lệch). Đáy Cyclist ở `lo4` biến thiên mạnh theo địa hình từng frame (`−0,93 m` ở `s03f52` đến `−2,41 m` ở `s04f07`), không phải dịch cao độ đồng loạt. | Không dịch `dx/dy` hay `dz` cho `lo4`, tránh làm sai lệch các box đúng. |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | `lo4` · `s05f09 p1` (`pp_id=949`, Car) | Ngay cả sau khi scale cả lô Car lên `1,14/1,16/1,18`, box này vẫn chỉ dài `2,77 m` (< ngưỡng 3,23 m, cờ E3) và đáy cao `+0,36 m` (cờ E2), dù có 192 điểm LiDAR bên trong. | Ghi nhận lỗi E3 mức `chinh` trong `qc.csv` và đưa vào danh sách ví dụ của `TK-2.md` để đội model xử lý lỗi lẻ. |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: Cờ `L-Z` trên Cyclist ở `lo1` (+0,209 m) và `lo4` (+0,213 m) nằm ngay sát ngưỡng 0,20 m, cùng với kết quả QC của P1 ở `lo5`/`lo6` có tỉ lệ E6 rất cao (8/9 và 4/8) dù `batch_checks.py` báo `lo5` sạch — cần đối chiếu lại khi công bố đáp án ở T7.

## 3. Exit ticket

1. **Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**
   - Lỗi một box (`E1`–`E8`) chỉ xảy ra lẻ tẻ trên một vài đối tượng và phải sửa từng box hoặc ghi phiếu lỗi model; còn lỗi cả lô (`L-*`) lặp có hệ thống trên phần lớn/toàn bộ một class (hoặc cả lô) với độ lệch rõ rệt so với các lô còn lại và thường sửa được bằng một phép biến đổi chung (`fix_lot.py`).
   - Ví dụ `L-SIZE` trên `lo4`: trung vị kích thước Car là `3,54 × 1,49 × 1,27 m` (`n = 135`), tỉ lệ đạt Bảng 4.3 là `0%` (so với `51–69%` ở 5 lô còn lại, trung vị peers ~`4,04 × 1,73 × 1,50 m`), và lặp đều trên cả 6 frame (`s02f06` đến `s05f09`). Bất kỳ ai chạy `python src/batch_checks.py data` đều tái lập được đúng số đo này.

2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**
   - Giữ phép sửa khi chỉ số tổng hợp của script cải thiện rõ về mức các lô chuẩn, không phát sinh cờ mới nặng hơn, và xác minh trên các box khác (vòng 3 và mẫu QC) xác nhận box khớp điểm LiDAR/camera tốt hơn; nếu chỉ số xấu đi hoặc làm lệch thêm box thì hoàn tác ngay.
   - Ví dụ ở `lo4` sau khi chạy `fix_lot.py --class Car --scale-l 1.14 --scale-w 1.16 --scale-h 1.18 --keep-base`: Car từ `3,54 × 1,49 × 1,27 m` (`0%` Bảng 4.3, `fit_dx = −0,3 m`) cải thiện thành `4,04 × 1,72 × 1,50 m` (`50%` Bảng 4.3, `fit_dx = 0,0 m`, hết cả 2 cờ `L-SIZE` và `L-XY`). Xác minh bằng cách đẩy `ket-qua/lo4_fixed.json` lên task mới từ `data/lo4/cvat.zip` và kiểm tra trên các box khác vòng 2 (9 box mẫu QC của `lo4` đạt 5/9 OK, 0 lỗi `nang`, gợi ý **Release**).

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**
   - Theo quy định mốc khóa bài ([CHECKPOINTS.md](../../CHECKPOINTS.md) và [README.md](../../README.md)), mỗi lô cần QC tối thiểu **8 box** (tổng ≥ 60 box). Nếu lô sau sửa chỉ còn **7 box** đủ điều kiện QC (mẫu quá nhỏ, không đủ ngưỡng ≥ 8), nhóm chọn quyết định **`Hold`** (tạm giữ do mẫu chưa đủ điều kiện QC), ghi rõ lý do vào trường **`qc_shortfall`** trong `ket-qua/diagnosis.json` (kèm `root_cause` phù hợp) và giải thích trong `ket-qua/decision.md`.
