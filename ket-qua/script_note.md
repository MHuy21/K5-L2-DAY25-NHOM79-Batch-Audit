# Ghi chú script · Nhóm NHOM79

Lệnh: `python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv`. Chỉ xét box trong 50 m. "Các lô khác" là trung vị của 5 lô còn lại.

## 1. Quy tắc đo cả batch bắt được gì, với ngưỡng nào

| Quy tắc | Mã | Ngưỡng | Cảnh báo ở lần chạy đầu |
|---|---|---|---|
| `batch_rule_base` | L-Z | Car: đáy box cách mặt đất quanh box > 0,20 m. Cyclist, Pedestrian: cần cả điều đó và lệch tham chiếu > 0,25 m | **lo6**: Car đáy −1,23 m (tham chiếu −1,74), cách đất +0,52 m (n=128), Cyclist +0,56 m (n=59). lo1, lo4: chỉ Cyclist, sát ngưỡng |
| `batch_rule_size` | L-SIZE | trung vị một cạnh lệch > 8% so với các lô khác (Car còn phải lệch > 8% so với 4,42 × 1,80 × 1,55 m), hoặc tỉ lệ trong Bảng 4.3 < 70% và thấp hơn các lô khác > 20 điểm % | **lo4**: Car 3,54 × 1,49 × 1,27 m, bằng 0,88 / 0,86 / 0,85 lần các lô khác, 0% trong Bảng 4.3 (các lô khác 57%). lo2: chỉ Cyclist |
| `batch_rule_xy` | L-XY | độ dịch ngang làm điểm LiDAR nằm trong box Car nhiều nhất, cách độ dịch của các lô khác > 0,20 m | **lo1**: cần dx −0,35, dy +0,30 m (n=118 Car). lo4: xem mục 2 |
| `batch_rule_yaw_cyclist` | L-YAW | > 30% Cyclist quay ngược Car gần nhất trong 8 m, n ≥ 8 | lo3: 41% (n=17), lo6: 37% (n=27) |
| `batch_rule_yaw_car` | L-YAW | góc xoay khớp điểm nhất của Car cách các lô khác > 10° | không lô nào |
| `batch_rule_other` | L-OTHER | tỉ lệ box < 5 điểm hoặc box trùng chỗ ≥ 10% và gấp > 2 lần các lô khác | không lô nào |

Phép sửa thử (trên bản sao tạm, không nộp) rồi đo lại:

| Phép thử | Trước | Sau |
|---|---|---|
| lo1: `--dx -0.35 --dy 0.3` | độ dịch khớp (−0,40; +0,30) m, xoay −11° | (0,00; 0,00) m, xoay −1° |
| lo4: Car `--scale-l 1.14 --scale-w 1.16 --scale-h 1.18 --keep-base` | Car 3,54 × 1,49 × 1,27 m | 4,04 × 1,72 × 1,50 m, độ dịch khớp (0,00; 0,00) m |
| lo6: `--dz -0.47` | đáy Car −1,23 m, cách đất +0,52 m | −1,70 m, cách đất +0,05 m |

## 2. Cảnh báo nhầm đã thấy (batch nào, vì sao)

- **lo4 L-XY là nhầm:** box Car nhỏ nên độ dịch khớp điểm bị kéo lệch. Chỉ sửa kích thước thì độ dịch về (0; 0).
- **lo1 góc xoay −11° là nhầm** (không thành cờ): sửa độ dịch ngang thì góc về −1°.
- **lo2 L-SIZE (Cyclist) nghi nhầm:** cao 1,48 m so với 1,75 m ở các lô khác, 53% trong Bảng 4.3 so với 97%, nhưng trung vị chiều cao vẫn nằm trong khoảng 1,4–2,0 m. lo2 khác nguồn với 5 lô kia (không có `pp_id`, `warn`, `score`; có Truck và Bus), Car 4,39 × 1,83 × 1,56 m khớp cỡ điển hình VF, nên so với các lô khác kém tin cậy.
- **lo1, lo4 L-Z (Cyclist) chưa kết luận:** cách đất 0,21 m, vừa quá ngưỡng 0,20 m, trong khi Car bình thường (0,07 và 0,09 m). Đáy Cyclist lại cao hơn tham chiếu 0,38 và 0,42 m, và ở lo1 khoảng cách tới đất tăng lên 0,31 m sau khi sửa dịch ngang. Cần xem góc nhìn bên.
- **lo3, lo6 L-YAW yếu:** 41% và 37% so với 0–26% ở các lô còn lại, mẫu nhỏ. Cần xem camera ít nhất 2 lần trước khi sửa.

## 3. Thứ script không bắt được và cách nhóm bù bằng cách mở box

- Car quay ngược 180°: box đối xứng nên số điểm bên trong không đổi. Bù bằng camera khi mở box.
- Sai class, thiếu box (E5), box ma có đủ điểm: không có quy tắc cả lô. Bù bằng mở box ngẫu nhiên và QC.
- Lỗi chỉ ở một frame hoặc một dải khoảng cách: trung vị cả lô che mất. Xem thêm `flags.csv`.
- Class có ít box: lo5 Pedestrian cách đất 0,49 m (n=10) không thành cờ vì chỉ lệch tham chiếu 0,13 m.
- lo5 không có cờ nào; vẫn mở box theo kế hoạch.

## Cách kiểm quy tắc do AI gợi ý

Coach cho phép dùng AI. Các quy tắc cả lô do AI viết, chỉ làm việc với số đo từ box và điểm LiDAR trên máy P1. Đã kiểm: 5 test của `tests/test_tools.py` đạt trên dữ liệu giả; sửa thử rồi đo lại như bảng ở mục 1. Chưa mở box nào để xác nhận; việc đó làm ở T4.
