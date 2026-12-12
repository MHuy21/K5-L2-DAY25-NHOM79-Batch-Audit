# Báo cáo cá nhân · Day 25 · Phạm Minh Quân (P2) · NHOM79

- MSSV: 2A202603307
- Mã vai: P2 (kế hoạch, luật quyết định, báo cáo lỗi model, `decision.md`)
- Lô theo vòng: vòng 1 đọc báo cáo lo3, lo4 · vòng 2 mở box và sửa lo1, lo2 · vòng 3 xác minh lo5, lo6

> Các ô đánh dấu **[điền]** là chỗ chỉ người trực tiếp nhìn CVAT biết; phải điền hoặc xóa trước khi push.

## 1. Phần việc của tôi

| Việc | Kết quả | Tệp |
|---|---|---|
| Soát kế hoạch (T2) | Đọc lại 4 giả thuyết H1–H4 và ngân sách 40 lượt trước 15:00 | `ket-qua/audit_plan.md` |
| Vòng 1 · lo3, lo4 | Đọc `batch_report.json`, nhắn nhóm lỗi nghi và box nên mở | (chat nhóm) |
| Vòng 2 · lo1, lo2 | Xác nhận L-XY ở lo1 và sửa; lo2 không sửa | `ket-qua/lo1_fixed.json` |
| Vòng 3 · lo6 | Dựng task mới chứa `lo6_fixed.json`, xem box sau sửa | task CVAT 55 |
| T5 | Báo cáo lỗi model và phiếu TK-1 | `ket-qua/model_defect_report.md`, `ket-qua/tickets/TK-1.md` |
| T6 | Bản nháp quyết định 6 lô; QC lo1, lo2 | `ket-qua/decision.md`, `ket-qua/qc.csv` **[điền: đã QC bao nhiêu/22 dòng]** |

Công cụ tôi viết ngoài repo để xuất job CVAT có box nghiêng và so với pre-label gốc: `E:\AI-Vin-Lab\other\d25\` (`fetch_job_tolerant.py`, `compare_lots.py`). Script có sẵn `quality_3d.py fetch-job` dừng ở shape 4599 vì box nghiêng (roll/pitch khác 0), nên tôi viết bản không dừng.

## 2. Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
|---|---|---|---|
| T1 · Frame đo mốc | Không phải phần của tôi; P3 (Tài) làm | — | — |
| Lô vòng 1 (lo3, lo4) | lo3 nghi L-YAW Cyclist. lo4 có 3 cờ nhưng lỗi thật nhiều khả năng chỉ là L-SIZE Car | lo3: 41% Cyclist ngược (n=17 cặp, ngưỡng 30%). lo4: Car 3,54 × 1,49 × 1,27 m, bằng 0,875 / 0,856 / 0,852 lần các lô khác, 0% trong Bảng 4.3 (các lô khác 51–69%) | lo3 cần xem camera ít nhất 2 lần. lo4 cần mở một box Car để tách L-SIZE khỏi L-XY và L-Z |
| Lô vòng 2 (lo1, lo2) | lo1: lỗi cả lô L-XY trên Car, đã sửa. lo2: không xác nhận được lỗi cả lô, không sửa | lo1: khớp điểm n=118 Car cho dịch (−0,40; +0,30) m, các lô khác (−0,05; 0,00); sửa tay 49 Car trong CVAT cho trung vị dx −0,32 m, dy +0,34 m, dz 0,00, kích thước và yaw không đổi. lo2: Car 4,39 × 1,83 × 1,56 m khớp cỡ VF; Cyclist chỉ 53% trong Bảng 4.3 (các lô khác 96%) | lo2: không có hệ số co giãn chung nào cải thiện được; còn nghi do lo2 khác nguồn các lô kia (không có `pp_id`, `warn`, `score`) |
| Lô vòng 3 (lo5, lo6) | lo6 sau sửa `dz −0,45` về đúng mặt đường; lo5 sạch theo script | lo6: đáy Car −1,23 → −1,74 m, cách đất 0,52 → 0,02 m. Hai Car tôi chọn để xem, đo từ `lo6_fixed.json`: `s05f41 p1` đáy −1,706 m, `s03f57 p29` đáy −1,611 m (tham chiếu −1,74) **[điền: đã mở trong CVAT chưa, thấy gì ở góc bên]** | lo5: **[điền: đã mở 2 box chưa]**. QC của P1 ghi E6 (box giả) ở 8/9 box lo5 và 4/8 box lo6, trong khi script báo lo5 sạch; cần hỏi P1 cách xác định box |
| Một cảnh báo của script mà tôi cho là nhầm | lo4 L-XY là cảnh báo nhầm | `fit_dx` −0,3 m ở lo4. Sau khi P3 chỉ sửa kích thước Car (không dịch), độ dịch khớp về (0,0; 0,0) trong `batch_report_sau_sua.json`. Box nhỏ kéo lệch độ dịch khớp điểm | Quy tắc `batch_rule_xy` nên chạy lại sau khi sửa kích thước, hoặc không báo L-XY khi L-SIZE cùng class đang cờ |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | **[điền: một box thật bạn đã gặp; nếu không có thì xóa dòng này]** | | |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: lo2. Tôi ghi Release dù `batch_report_sau_sua.json` vẫn cờ L-SIZE Cyclist (53% trong Bảng 4.3, n=30), vì Car đúng cỡ và thử co giãn Cyclist trên bản sao làm tỉ lệ này giảm xuống 47%. README xếp bằng chứng mơ hồ vào Hold, nên đây là chỗ nhóm lệch luật và tôi đã ghi lý do vào `decision.md`. Nếu đáp án cho thấy lo2 có lỗi cả lô thì tôi đã bỏ sót ở Cyclist, và lý do dễ nhất là tôi chỉ mở 4 box.

## 3. Exit ticket

**1. Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo.**

Lỗi một box là một box lệch riêng, mỗi box lệch một kiểu, và nhóm chỉ ghi vào phiếu lỗi. Lỗi cả lô là cùng một vector lệch lặp trên cả một class, nên một phép biến đổi cho mọi box là sửa được. Ví dụ `L-XY` ở lo1 (Car): `batch_rule_xy` khớp điểm LiDAR trên n=118 Car cho độ dịch (−0,40; +0,30) m, trong khi các lô khác là (−0,05; 0,00) m. Tôi kiểm bằng cách độc lập khác: sửa tay trong CVAT 49 Car, trung vị dx −0,32 m, dy +0,34 m, dz 0,00, kích thước giữ nguyên. Hai cách đo (LiDAR và mắt nhìn) cho cùng hướng và gần cùng độ lớn, và hướng đó giống nhau ở cả 6 frame của lô. Người khác xác minh bằng `python src/batch_checks.py data --out ...` rồi xem `lo1`, `batch_rule_xy`, hoặc so `lo1_fixed.json` với `data/lo1/prelabel.json`.

**2. Sau một phép sửa, bằng chứng nào cho giữ hay hoàn tác?**

Tôi giữ phép sửa lo1: `python scripts/fix_lot.py data/lo1/prelabel.json --out ket-qua/lo1_fixed.json --class Car --dx -0.32 --dy 0.34` (142 Car). Trước sửa độ dịch khớp là (−0,40; +0,30) m, sau sửa là (−0,05; 0,00) m, và cờ L-XY biến mất ở `batch_report_sau_sua.json`. Kích thước, độ cao, yaw không đổi nên không phải đổi sai thứ khác. Để xác minh trên box khác (không dùng 49 box tôi đã sửa tay để ước lượng tham số), tôi dùng các Car trong mẫu QC của lo1, ví dụ `s03f21 p11` (561 điểm) và `s05f39 p29` (850 điểm): tâm box phải nằm giữa cụm điểm khi nhìn từ trên **[điền: kết quả xem trong CVAT]**. Tôi hoàn tác khi chỉ số xấu đi; ví dụ ở lo2, thử co giãn Cyclist (`--scale-l 0.97 --scale-w 0.888 --scale-h 1.188`) trên bản sao làm tỉ lệ trong Bảng 4.3 giảm 0,53 → 0,47, nên tôi không đưa vào `ket-qua/`.

**3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**

**Hold**, vì QC cần ít nhất 8 box mỗi lô. Nhóm xem hết 7 box, lệnh rút mẫu bù từ lô khác cho đủ 60. Ghi hai chỗ: `ket-qua/diagnosis.json` thêm `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"` kèm `root_cause` (Hold cần nguyên nhân gốc); và `ket-qua/decision.md` ghi lý do. Giữ Hold đến lúc nộp.

## 4. Điều tôi bỏ sót

**[điền sau khi Coach công bố đáp án ở T7]** Ứng viên đã biết trước: lo2 Cyclist (cờ L-SIZE tôi không xác nhận), L-Z Cyclist ở lo1 và lo4 (cách đất 0,21 m, sát ngưỡng 0,20 m), và Car quay ngược 180° mà script không thấy được.
