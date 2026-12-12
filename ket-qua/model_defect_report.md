# Báo cáo lỗi model · Nhóm NHOM79

## 1. Tóm tắt

Model PointPillars mắc lỗi cả lô ở 4 trong 6 lô, mỗi lô một kiểu khác nhau, nên không phải thói quen chung của model: **lo1** L-XY (toàn bộ 142 Car lệch tâm trung vị dx −0,32 m, dy +0,34 m), **lo3** L-YAW (Cyclist quay ngược, 41% theo script), **lo4** L-SIZE (Car co nhỏ 12–15% cả 3 chiều, 0% trong Bảng 4.3 so với 51–69% ở các lô khác), **lo6** L-Z (mọi class nổi cao khoảng 0,45–0,52 m so với mặt đất). lo5 không có cờ L-* ở script, nhưng QC sau đó thấy E6 lặp 8/12 và trả Rework; lo2 còn cờ L-SIZE trên Cyclist (thấp, 53% trong Bảng 4.3) mà nhóm chưa xác nhận được là lỗi cả lô hay do lo2 khác nguồn. Cả 4 lô hỏng đã sửa bằng `fix_lot.py`; chạy lại `batch_checks.py` thì cờ L-XY (lo1, lo4), L-SIZE (lo4), L-Z Car (lo6) và L-YAW (lo3) đều biến mất. Còn lại: L-YAW lo6 sát ngưỡng (0,33, n=15) và L-Z Cyclist ở lo1, lo4 (0,21 m, vừa quá ngưỡng 0,20 m).

## 2. Lỗi theo class × khoảng cách × batch

Mỗi ô là **số box bị cờ E2 hoặc E3 / số box** của class đó trong dải khoảng cách (cự ly ngang tới xe thu dữ liệu, chỉ box trong 50 m). Viết "trước sửa → sau sửa" khi lô có tệp `_fixed.json`.

| Batch | Class | < 15 m | 15–30 m | 30–50 m | Nguồn số |
|---|---|---:|---:|---:|---|
| lo1 | Car | 9/29 → 10/30 | 19/55 → 19/54 | 23/57 → 21/58 | `batch_checks` (rule_base, rule_size) trên prelabel và `lo1_fixed.json` |
| lo1 | Cyclist | 7/9 | 21/35 | 7/25 | như trên (không sửa) |
| lo2 | Car | 1/17 | 3/17 | 4/27 | như trên (không sửa) |
| lo2 | Cyclist | 0/3 | 5/16 | 4/11 | như trên (không sửa) |
| lo3 | Car | 4/31 | 5/43 | 22/64 | như trên (không sửa Car) |
| lo3 | Cyclist | 4/9 | 5/15 | 6/14 | như trên (sửa yaw không đổi E2/E3) |
| lo4 | Car | 17/28 → 10/28 | 23/51 → 15/51 | 22/56 → 12/56 | như trên, `lo4_fixed.json` |
| lo4 | Cyclist | 3/4 | 10/16 | 1/10 | như trên (không sửa) |
| lo5 | Car | 8/29 | 13/36 | 15/58 | như trên (không sửa) |
| lo5 | Cyclist | 3/4 | 9/24 | 6/21 | như trên (không sửa) |
| lo6 | Car | 29/32 → 5/26 | 32/51 → 8/34 | 30/45 → 10/39 | như trên, `lo6_fixed.json` |
| lo6 | Cyclist | 9/9 → 4/8 | 25/31 → 18/28 | 6/19 → 8/17 | như trên, `lo6_fixed.json` |

Đọc bảng:

- Lỗi cả lô thấy ngay ở **mọi dải khoảng cách** của class bị lỗi: lo6 Car cờ 91%, 63% và 67% trước sửa, về 19%, 24% và 26% sau sửa; lo4 Car cờ 61%, 45% và 39% trước sửa, về 36%, 29% và 21% sau sửa. Tức đây là lỗi cả lô thật, không phải lỗi xa.
- Ngoài lô hỏng, tỉ lệ cờ lẻ ở Car tăng nhẹ theo khoảng cách ở lo3 (13% ở dưới 15 m so với 34% ở 30–50 m), phù hợp với việc box xa ít điểm LiDAR và đáy khó ước lượng. Chưa kết luận đó là lỗi model, vì ước lượng mặt đất cũng kém hơn ở xa.
- Cyclist gần xe (< 15 m) bị cờ nhiều ở lo1 (7/9), lo4 (3/4), lo6 (9/9); mẫu ở dải này chỉ 4–9 box nên chỉ ghi nhận, không kết luận.
- Sau khi sửa, số box lo1 Car trong từng dải đổi nhẹ (29 → 30, 55 → 54, 57 → 58); nhiều khả năng do box sát mốc 15 m và 30 m bị dịch sang dải khác khi tịnh tiến (dx −0,32; dy +0,34). Chưa kiểm từng box.

Tổng cờ của lần chạy đầu (`flags.csv`, 516 cờ): E2 = 400 (77,5%), E3 = 66 (12,8%), E6 = 50 (9,7%); lo6 có 135 cờ E2 một mình, lo1 90, lo5 61, lo4 52, lo3 47, lo2 15.

## 3. Nguyên nhân gốc

Cách phân biệt: pre-label do model vẽ trên chính đám điểm LiDAR đó. Nếu mọi box của một class lệch **cùng một vector** so với điểm LiDAR thì model không thể tự gây ra lệch đồng nhất như vậy (box đi theo điểm); vector chung là dấu hiệu của bước biến đổi sau suy luận. Nếu kích thước hoặc hướng sai theo tỉ lệ nhất quán thì là cách model hoặc bước hậu xử lý ước lượng.

| Batch | Nguyên nhân (nhãn / model / cảm biến / quy trình) | Bằng chứng |
|---|---|---|
| lo1 | **quy trình** (phép chuyển toạ độ hoặc calib áp sau suy luận) | Khớp điểm cho Car n=118: dịch (−0,40; +0,30) m so với các lô khác (−0,05; 0,00). Sửa thủ công trong CVAT 49 Car: trung vị dx −0,32 m, dy +0,34 m, dz 0,00, kích thước giữ nguyên, tức một vector tịnh tiến chung. Sau `fix_lot.py --dx -0.32 --dy 0.34`: dịch về (−0,05; 0,00), cờ L-XY mất |
| lo2 | **chưa kết luận** (nghiêng về model; bằng chứng mơ hồ) | Car 4,39 × 1,83 × 1,56 m khớp cỡ điển hình VF; đáy Car −1,75 m (tham chiếu −1,74). Cyclist còn cờ L-SIZE (trung vị cao 1,48 m, rộng 0,78 m, 53% trong Bảng 4.3 so với 96% ở lô khác). Thử co giãn `--scale-l 0.97 --scale-w 0.888 --scale-h 1.188` trên bản sao tạm kéo trung vị Cyclist về 1,89 × 0,70 × 1,75 m (đúng trung vị các lô khác) nhưng tỉ lệ trong Bảng 4.3 lại **giảm** 0,53 → 0,47, nên không áp. Hai kết quả mâu thuẫn: trung vị khớp mà phân bố không khớp, tức không phải một hệ số chung; có thể do lo2 khác nguồn các lô kia (không có `pp_id`, `warn`, `score`; có Truck, Bus) nên không so chéo được. Chỉ mở 4 box Cyclist, chưa đủ chắc |
| lo3 | **model** (nhầm đầu và đuôi Cyclist) | `batch_report.json`: 41% Cyclist quay ngược Car gần nhất (n=17 cặp, ngưỡng 30%). Sửa yaw cho 38 Cyclist; sau sửa còn 18% (n=17), cờ L-YAW mất. Car yaw bình thường, nên lỗi riêng ở vật mảnh, đúng giả thuyết H3 |
| lo4 | **model** (hệ số quy mô kích thước Car) | Car 3,54 × 1,49 × 1,27 m = 0,875 / 0,856 / 0,852 lần các lô khác, cả ba chiều cùng một tỉ lệ; 0% trong Bảng 4.3 (các lô khác 51–69%). `lo4_fixed.json` co giãn `--scale-l 1.14 --scale-w 1.16 --scale-h 1.18 --keep-base`: Car về 4,04 × 1,72 × 1,50 m, cờ L-SIZE và L-XY đều mất (L-XY là cảnh báo nhầm do box nhỏ kéo lệch độ dịch khớp) |
| lo5 | không có cờ L-* từ script; QC E6 8/12 | `batch_report.json` L-NONE, trước và sau. Đáy Car −1,62 m, cách đất 0,14 m (lớn nhất trong 5 lô không phải lo6, nhưng dưới ngưỡng 0,20 m) |
| lo6 | **quy trình** (độ cao hoặc phép chuyển toạ độ z) | Đáy Car −1,23 m so với −1,74 m; cách đất 0,52 m (Car), 0,56 m (Cyclist), 0,87 m (Pedestrian), đều ba class cùng nổi theo cùng một mức. Dịch `dz −0.45` cả lô: Car đáy −1,74 m, cách đất 0,02 m; cờ L-Z mất. Nguyên nhân cụ thể (độ cao lắp cảm biến hay phép chuyển toạ độ) chưa phân biệt được từ dữ liệu có |

Hai nguyên nhân `quy trình` (lo1, lo6) cần đội model kiểm lại bước chuyển toạ độ sau suy luận cho các lô này. Hai nguyên nhân `model` (lo3, lo4) là hành vi ước lượng nhất quán của model trên class đó.

## 4. So với Day 24

Nguồn Day 24: `member_report_v1.md`, `script_report.md` và `qc_gate_r2.md` của nhóm.

| Điểm yếu nhóm ở Day 24 | Số Day 24 | Hôm nay ở pre-label của model |
|---|---|---|
| **E2 đáy hộp lệch mặt đường** là lỗi chiếm nhiều nhất và hay bị bỏ lọt | 20/29 dòng lỗi vòng 2 là E2 (69%); K1 bỏ lọt 8/79 hộp E2 ở L2 (10,1 lỗi/100 hộp); cờ `R_DAY` bị ghi `giu` thay vì sửa ở cổng QC | E2 cũng là loại cờ nhiều nhất: 400/516 cờ (77,5%); ở lo6 là lỗi cả lô thật (+0,52 m). Giống nhau ở **kiểu lỗi** (đáy lệch) nhưng khác **nguồn**: Day 24 là người gán bỏ sót, hôm nay là model lệch đồng loạt |
| **E3 kích thước ra ngoài Bảng 4.3**, thấy rõ ở người gán phần L1 | 6/11 lỗi của tác giả A (L1) là E3; `R_SIZE` 22 cờ | lo4: 0% Car trong Bảng 4.3, 49 cờ E3 trên 135 Car (so với 0–3 cờ ở các lô PointPillars khác); lo2 Cyclist cao thấp, 53% trong Bảng 4.3. Cùng kiểu lỗi, nhưng hôm nay có một nguyên nhân chung (một hệ số co giãn) nên sửa được cả lô bằng một phép co giãn, khác hẳn sửa từng hộp ở Day 24 |
| **E1 hướng đầu và script không đo được ngược đầu** | `R_HEADING` 22 cờ, `R_NGUOC` 6 cờ, khớp audit 0; bỏ lọt E1 ở L3 `s02f03` (xe cách 49,7 m quay ngược); `R_HEADING` cờ nhầm ở `s02f09` (xe chạy ngang giao lộ) | lo3: 41% Cyclist ngược, lo6: 37% (nhưng còn 33% với n=15 sau sửa, sát ngưỡng). Lần này luật cả lô đo được Cyclist ngược nhờ so với Car gần nhất trong 8 m, còn Car quay ngược 180° vẫn **không đo được** vì box đối xứng |

Bài học chung: ở Day 24, tin vào cờ của script đo mà không có đo độc lập (recall 1,0 là do cả 29 dòng audit nằm trên hộp đã bị gắn cờ) làm nhóm tưởng đã bắt hết lỗi. Hôm nay lặp lại nguy cơ đó ở hai chỗ: L-XY của lo4 là cờ nhầm (box nhỏ kéo lệch độ dịch khớp), và L-Z Cyclist của lo1, lo4 vừa quá ngưỡng 0,20 m (0,21 m) trong khi Car bình thường; cần xem bên hông thay vì tin số.

## 5. Chưa xem

- **Thiếu box (E5) và sai class (E4):** script cả lô không có quy tắc cho hai lỗi này; nhóm chỉ thấy khi mở box và QC, ngân sách 40 lượt không đủ quét. Chưa biết tỉ lệ thật.
- **Car quay ngược 180° (E1):** box đối xứng, số điểm trong box không đổi, script không thấy; chỉ phát hiện bằng camera.
- **Truck và Bus:** chỉ có ở lo2 (8 Truck, 2 Bus), n quá nhỏ để kết luận; Bus 50% trong Bảng 4.3 chỉ từ 2 box. lo2 cũng khác nguồn với 5 lô còn lại nên so sánh chéo kém tin cậy.
- **Pedestrian ở mọi lô** (n=5–14 mỗi lô): lo5 Pedestrian cách đất 0,49 m (n=10) không thành cờ vì chỉ lệch tham chiếu 0,13 m; chưa mở box nào để xác nhận.
- **L-Z Cyclist ở lo1 và lo4:** cách đất 0,209 và 0,213 m (ngưỡng 0,20 m), đáy cao hơn tham chiếu 0,38–0,42 m trong khi Car của cùng lô bình thường. Chưa xem góc bên đủ số box để phân biệt lỗi thật với đặc điểm của Cyclist (đáy khó ước lượng vì bánh xe mảnh). Cần cho đội model xem.
- **Box ngoài 50 m** và lỗi **đánh dấu bị che (E8)**: không đo.
- **Lỗi chỉ ở một frame hoặc một dải khoảng cách:** trung vị cả lô che mất; bảng mục 2 chỉ nhìn ba dải, chưa tách theo frame.
- **Camera:** chỉ xem camera ở số ít box (nghi L-YAW cần ≥ 2 lần camera); phần lớn kết luận dựa trên số đo từ box và điểm LiDAR.

## 6. Bổ sung sau QC 60 box

`qc.csv` đã chấm đủ 60 box trên file cuối: lo1 12, lo2 10, lo3 8, lo4 9, lo5 12, lo6 9. P1 xác nhận trực quan box ma E6 ở lo5 8/12 (66,7%) và lo6 4/9 (44,4%). Vì cùng lỗi lặp trên hơn 30% mẫu ở mỗi lô, nhóm chọn **Rework lo5 và lo6** sau sửa; bằng chứng và ví dụ ở [TK-4](tickets/TK-4.md). Lo5 vẫn L-NONE theo script cả lô, cho thấy quy tắc hiện tại bỏ sót E6 lặp. L-Z của lo6 đã được hạ; quyết định Rework còn lại dựa vào E6. Nguyên nhân gốc sau sửa nghi model, còn L-Z ban đầu nghi quy trình.

Lỗi E6 của mẫu QC không cho biết chính xác tỉ lệ E6 trên toàn bộ lô; 12 và 9 box là mẫu kiểm. Các cờ E2/E3 trong bảng ở mục 2 là đầu ra script, không thay thế xác nhận box ma bằng CVAT.
