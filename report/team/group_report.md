# Báo cáo nhóm · Day 25 · NHOM79 (L2)

Nhóm gồm P1 Dương Mạnh Huy, P2 Phạm Minh Quân và P3 Nguyễn Chí Tài; phân công trong [TEAM.md](../../TEAM.md). Sáu lô có 1.092 box pre-label ban đầu. Nhóm dùng script để đo cả lô, sửa các sai lệch có phép chung rồi rút QC 60 box bằng `random.seed("NHOM79")`.

| Lô | Chẩn đoán ban đầu | Bản cuối và kết quả đo lại | QC sau sửa | Quyết định trước phản biện |
|---|---|---|---|---|
| lo1 | L-XY Car, fit (−0,40; +0,30) m | Dịch 142 Car (−0,32; +0,34) m; fit về (−0,05; 0,00); còn cờ L-Z Cyclist sát ngưỡng 0,209 m | 12 box, E2 chính 3/12, không mã nào vượt 30% | Release |
| lo2 | Cờ L-SIZE Cyclist nhưng không xác nhận lỗi cả lô | Giữ bản gốc; phép co giãn thử làm tỉ lệ đúng Bảng 4.3 giảm 53% xuống 47% | 10 box, E3 chính 2/10 | Release |
| lo3 | L-YAW Cyclist, 41% ngược Car gần nhất (17 cặp) | Xoay 38 Cyclist 180°; tỉ lệ còn 18%; P1 xác minh 2 box khác đều OK | 8 box, E6 chính 1/8 | Release |
| lo4 | L-SIZE Car, trung vị 3,54 × 1,49 × 1,27 m | Co giãn 135 Car thành 4,04 × 1,72 × 1,50 m; hết L-SIZE và L-XY; P1 xác minh 2 box khác đều OK | 9 box, lỗi chính rải rác 2/9 | Release |
| lo5 | Không có cờ cả lô | Giữ bản gốc | 12 box, E6 chính 8/12, đã xác nhận trực quan | Rework |
| lo6 | L-Z cả lô, đáy Car cách đất +0,52 m | Hạ 0,45 m và rà tay; đáy Car còn +0,016 m, cờ E2 giảm 135 xuống 55 | 9 box, không E2, nhưng E6 chính 4/9, đã xác nhận trực quan | Rework |

Báo cáo [trước sửa](../../ket-qua/batch_report.json), [sau sửa](../../ket-qua/batch_report_sau_sua.json), [QC](../../ket-qua/qc.csv), [diagnosis](../../ket-qua/diagnosis.json) và [phiếu lỗi](../../ket-qua/tickets/) là các bằng chứng chính. Lo1 và lo4 còn cờ L-Z Cyclist ở mức 0,209 và 0,213 m, rất gần ngưỡng 0,20 m; QC chưa xác nhận lỗi lặp rõ hơn các lô khác. Lo6 còn cờ L-YAW Cyclist 33% trên 15 cặp, cũng sát ngưỡng; phán quyết Rework dựa trên E6 đã xác nhận.

Riêng P1 mở 200 box ở T4: 192 lo6, 4 lo5, 2 lo3, 2 lo4. Tổng này đã vượt ngân sách nhóm 40 lượt 160 lượt, chưa kể các lượt P2/P3 chưa có nhật ký. Đây là sai lệch lớn nhất giữa kế hoạch và thực tế. Lần sau cần dừng ở mẫu theo kế hoạch, sửa cả lô rồi xác minh trên box khác.

T1 đã có pre-label PointPillars 19 box cho `s01f21`, bản v1 Day 24 lưu ở repo cũ (11 box), và kết quả `checks.py` 9 cờ trên 8 box. Không có snapshot CVAT sau khi sửa 10 box, nên chưa đo được công sửa thực tế. Nhật ký T4 của P2/P3 chưa được gộp vào `audit_log.csv`; file hiện chỉ chứa phần P1. Coach chưa công bố đáp án/phản biện, nên chưa có kết luận sau phản biện hoặc `verdict_revised.json`.


## Trạng thái khi nộp

Tại thời điểm đặt submit-d25, Coach chưa công bố đáp án hoặc phản biện T7. Nhóm chưa có bằng chứng mới để đổi phán quyết, nên kết luận cuối của sáu lô giữ như tại lock-d25 và không tạo verdict_revised.json. Slide 4 của present.pdf thể hiện kết luận trước phản biện. Hai giới hạn về snapshot CVAT T1 và nhật ký mở box T4 của P2/P3 vẫn được ghi rõ ở trên.
