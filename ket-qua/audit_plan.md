# Kế hoạch kiểm định · Nhóm NHOM79

Căn cứ lúc lập: số box theo class và danh sách frame của 6 lô (mỗi lô 6 frame; đếm mọi box, chưa lọc 50 m), bảng tham chiếu trong README. Chưa chạy script đo và chưa mở box nào.

| Lô | Car | Cyclist | Pedestrian | Truck | Bus | Tổng |
|---|---:|---:|---:|---:|---:|---:|
| lo1 | 142 | 69 | 9 | 0 | 0 | 220 |
| lo2 | 82 | 34 | 14 | 11 | 4 | 145 |
| lo3 | 138 | 38 | 7 | 0 | 0 | 183 |
| lo4 | 135 | 30 | 5 | 0 | 0 | 170 |
| lo5 | 123 | 49 | 10 | 0 | 0 | 182 |
| lo6 | 128 | 59 | 5 | 0 | 0 | 192 |

## 1. Giả thuyết (mỗi giả thuyết có cách bác bỏ)

- H1 (L-Z): ít nhất một lô có box Car nổi hoặc chìm đồng loạt, vì độ cao lắp cảm biến của dữ liệu huấn luyện có thể khác VF. Bác bỏ nếu ở cả 6 lô, trung vị đáy Car lệch tham chiếu −1,74 m không quá 0,25 m **và** trung vị (đáy box − mặt đất quanh box) nằm trong ±0,20 m.
- H2 (L-SIZE): ít nhất một lô có Car sai kích thước đồng loạt, vì cỡ xe trong dữ liệu huấn luyện có thể khác Car điển hình VF (4,42 × 1,80 × 1,55 m). Bác bỏ nếu ở cả 6 lô, trung vị dài, rộng, cao của Car lệch không quá 8% so với trung vị của các lô còn lại và ≥ 70% box nằm trong Bảng 4.3.
- H3 (L-YAW): ít nhất một lô có Cyclist quay ngược đồng loạt, vì vật mảnh dễ bị nhầm đầu và đuôi. Bác bỏ nếu ở cả 6 lô, tỉ lệ Cyclist lệch yaw > 135° so với Car gần nhất trong 8 m không quá 30% (chỉ tính lô có ≥ 8 cặp).
- H4 (L-XY): ít nhất một lô có box lệch đồng loạt trên mặt bằng, ví dụ do sai calib hoặc sai quy trình chuyển toạ độ. Bác bỏ nếu ở cả 6 lô, độ dịch trung vị (tâm box − tâm điểm LiDAR trong box, theo x và y) cách trung vị của các lô còn lại không quá 0,20 m.

Nếu cả 6 lô cùng lệch như nhau thì ghi là lỗi của model, không ghi là lỗi riêng của một lô.

## 2. Thống kê sẽ tính (script)

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo |
|---|---|---|---|
| Trung vị đáy box (z − h/2) | cả 5 class, n ≥ 5 | đáy tham chiếu trong README | lệch > 0,25 m |
| Trung vị (đáy box − mặt đất quanh box) | Car, Cyclist, Pedestrian | 0 m | lệch > 0,20 m |
| Trung vị dài, rộng, cao | Car, Cyclist | trung vị các lô còn lại | lệch > 8% |
| Tỉ lệ box trong Bảng 4.3 | cả 5 class, n ≥ 5 | Bảng 4.3 | < 70% |
| Độ dịch tâm box so với tâm điểm trong box | Car (box ≥ 20 điểm) | trung vị các lô còn lại | > 0,20 m |
| Tỉ lệ Cyclist quay ngược (> 135°) | Cyclist có Car trong 8 m | mọi lô | > 30%, n ≥ 8 |
| Tỉ lệ box bị cờ E2, E3, E6 | mọi class | trung vị 6 lô | gấp > 2 lần |

Ngưỡng là mức khởi đầu. Đổi ngưỡng sau khi chạy script thì ghi ở mục 5.

## 3. Ngân sách 40 lần mở box

| Batch | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
|---|---:|---:|---:|---:|---:|
| lo1 | 0 | 4 | 2 | 1 | 7 |
| lo2 | 0 | 4 | 2 | 1 | 7 |
| lo3 | 0 | 4 | 2 | 0 | 6 |
| lo4 | 0 | 4 | 2 | 0 | 6 |
| lo5 | 0 | 4 | 2 | 1 | 7 |
| lo6 | 0 | 4 | 2 | 1 | 7 |
| **Cộng** | **0** | **24** | **12** | **4** | **40** |

Frame đo mốc T1 (s01f21) không thuộc 6 lô nên không tốn lượt.

Cách rút box (chỉ lấy box trong bán kính 50 m): vòng 2 mở 3 box bị cảnh báo nặng nhất của class bị nghi và 1 box ngẫu nhiên (seed `NHOM79`); lô không có cảnh báo thì mở 4 box ngẫu nhiên, ưu tiên đủ Car và Cyclist. Vòng 3 mở 2 box khác với vòng 2.

## 4. Khi nào dừng, khi nào kết luận

- Script cảnh báo một lô: mở tối đa 3 box để xác nhận, xem góc nhìn bên (độ cao, kích thước), góc nhìn trên (vị trí, hướng) và camera trước khi sửa cả lô. Nghi L-YAW thì xem camera ít nhất 2 lần.
- Kết luận là lỗi cả lô khi cảnh báo trên class có đủ box, lệch rõ so với các lô khác **và** ít nhất 2 trong 3 box mở xác nhận cùng một lỗi.
- Coi lô không có lỗi cả lô khi không chỉ số nào vượt ngưỡng; vẫn mở box ngẫu nhiên như mục 3 để tránh bỏ sót.
- Sau khi sửa: chạy lại script và mở 2 box khác. Chỉ số xấu đi thì hoàn tác.

## 5. Thay đổi sau khóa (ghi giờ và lý do)

- thay đổi 14:53: quy tắc L-Z cho Cyclist và Pedestrian cần cả hai điều kiện (lệch tham chiếu và cách đất) vì tham chiếu đổi theo địa hình.
- thay đổi 14:53: quy tắc L-SIZE cho Car chỉ cảnh báo khi lô cũng lệch > 8% so với cỡ điển hình VF, vì lo2 khớp cỡ điển hình nhưng khác trung vị các lô còn lại.
- thay đổi 14:53: đo L-XY bằng độ dịch làm điểm LiDAR nằm trong box nhiều nhất (thay cho tâm điểm trong box), vì tâm điểm bị kéo về phía mặt xe nhìn thấy.
- thay đổi 14:53: thêm quy tắc xoay Car > 10° (L-YAW) để không bỏ sót lỗi hướng không đảo đầu đuôi.
- thay đổi 14:53: quy tắc tỉ lệ cờ dùng box < 5 điểm và box trùng (ngưỡng ≥ 10% và gấp > 2 lần), bỏ E2 và E3 vì đã có quy tắc L-Z và L-SIZE.
- thay đổi 16:09: P1 mở toàn bộ 192 box của lo6 (kế hoạch: 7 lượt) để rà và sửa tay trong CVAT, nên ngân sách 40 lượt đã bị vượt. Nhật ký ghi đúng số lượt đã mở.
