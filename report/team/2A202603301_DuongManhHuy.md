# Báo cáo cá nhân · Day 25

- MSSV: 2A202603301
- Họ và tên: Dương Mạnh Huy
- Mã vai: P1 · NHOM79

## Phần việc

Tôi lập kế hoạch kiểm định, viết `src/batch_checks.py`, chạy báo cáo trước và sau sửa, rút mẫu QC seed NHOM79, sửa lo6 trong CVAT, ghi TK-3 và nhật ký 200 lượt mở box của P1. Tôi xác minh hai box lo3 và hai box lo4 sau sửa; cả bốn đều OK. Tôi đã chấm đủ 21 box P1 trong mẫu QC 60 box.

T1: PointPillars sinh 19 box cho `s01f21`. Bản v1 của frame này trong repo Day 24 có 11 box. So trực tiếp bằng quy tắc của `prelabel.py cost`: 9 giữ, 1 sửa, 9 xóa, 1 thêm, chi phí 4,2 nếu lấy v1 làm đích. Coach chưa cung cấp đầu vào T1 và nhóm chưa có snapshot sau khi sửa 10 box trong CVAT, nên không thể tính chi phí sửa thực tế hoặc mức cải thiện sau sửa.

## Phiếu cá nhân

| Phần | Kết luận | Bằng chứng | Cần làm tiếp |
|---|---|---|---|
| T1 | Đã so pre-label với Day 24 v1 và chạy checks.py | 19 box so với 11; chi phí khớp v1 là 4,2; checks.py tạo 9 cờ trên 8 box | Cần snapshot CVAT sau sửa để tính công sửa thực tế và đối chiếu lỗi script |
| Vòng 1 · lo1, lo2 | lo1 lệch ngang Car; lo2 có cờ kích thước Cyclist nhưng chưa đủ chứng minh lỗi cả lô | lo1 fit ngang về (−0,05; 0,00) m sau sửa; thử co giãn lo2 làm tỉ lệ đúng Bảng 4.3 giảm 53% xuống 47% | Theo dõi Cyclist lo2 |
| Vòng 2 · lo5, lo6 | lo6 đã sửa L-Z; lo5 có E6 lặp dù script báo L-NONE | lo6 đáy Car cách đất từ +0,52 xuống +0,016 m; QC lo5 E6 8/12 | Rework lo5 và lo6 để xử lý box ma |
| Vòng 3 · lo3, lo4 | Giữ phép xoay Cyclist lo3 và co giãn Car lo4 | lo3 `s01f33 p23,p6` OK; lo4 `s04f27 p6`, `s02f06 p18` OK | Theo dõi cờ L-Z Cyclist lo4 sát ngưỡng |
| Cảnh báo nhầm | lo4 L-XY do box Car quá nhỏ | Chỉ sửa kích thước, fit_x/y về (0; 0) m | Không dịch vị trí lo4 |
| Box tưởng có thể giữ | lo6 `s01f43 p2` không bị cờ box | Xem CVAT thấy E6, P1 đã xóa khỏi bản cuối | QC ngẫu nhiên để tìm lỗi script bỏ sót |

Sau khi mở box, tôi mở toàn bộ 192 box lo6 để rà và sửa tay, làm riêng P1 vượt ngân sách nhóm 160 lượt. Lần sau tôi sẽ giữ mức soi đã lập trong kế hoạch. P1 xác nhận trực quan E6 ở 8/12 box QC lo5 và 4/9 box QC lo6, nên chọn Rework hai lô sau sửa. Coach chưa công bố đáp án; chưa có kết luận sau phản biện.

## Exit ticket

**1. Lỗi cả lô khác lỗi một box thế nào?** Lỗi cả lô lặp cùng một sai lệch trên nhiều box và có thể sửa bằng một phép chung. Ở lo6, đáy Car ban đầu cách đất +0,52 m (n=128); hạ 0,45 m làm khoảng cách còn +0,016 m. Box ma E6 phải xử lý riêng.

**2. Sau sửa, bằng chứng nào để giữ hay hoàn tác?** Tôi giữ phép hạ lo6 vì đáy Car cải thiện từ +0,52 xuống +0,016 m và cờ E2 giảm từ 135 xuống 55. QC 9 box không còn E2. Tuy nhiên E6 vẫn có ở 4/9 box nên phán quyết cuối cho lo6 là Rework.

**3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC?** Chọn Hold, kiểm hết 7 box, ghi `qc_shortfall`, `verdict: Hold` và `root_cause` trong `diagnosis.json`, giải thích thêm ở `decision.md`.
