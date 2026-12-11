# TEAM · Day 25

- Mã nhóm: NHOM79
- Lớp: L2

Mỗi người có một mã vai `P1` … `P3`; dùng đúng mã này trong mọi nhật ký. T4 có 3 vòng, sau mỗi vòng lô chuyển sang người kế tiếp, nên mỗi lô qua 3 người.

## Thành viên

| MSSV | Họ và tên | Mã vai | Phần việc |
| --- | --- | --- | --- |
| 2A202603301 | Dương Mạnh Huy | P1 | Máy chung, script đo cả lô, rút QC, diagnosis, khóa và nộp bài |
| 2A202603307 | Phạm Minh Quân | P2 | Kế hoạch, luật quyết định, báo cáo lỗi model, slide |
|  | Nguyễn Chí Tài | P3 | T1, nhật ký và ngân sách, gộp QC, phiếu lỗi |

> Tài điền MSSV vào ô trống trước 17:15 rồi xóa dòng này.

## Chia vòng

| Vòng | P1 | P2 | P3 |
| --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3, lo4 | lo5, lo6 |
| 2 · Mở box và sửa | lo5, lo6 | lo1, lo2 | lo3, lo4 |
| 3 · Xác minh sau sửa | lo3, lo4 | lo5, lo6 | lo1, lo2 |

| Vai trò | Thành viên |
| --- | --- |
| Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc | P2 |
| Phụ trách script: `batch_checks.py`, `fix_lot.py` | P1 |
| Phụ trách nhật ký: nhật ký mở box và sửa, ngân sách, phiếu lỗi (báo cáo lỗi model: P2) | P3 |
| Phụ trách QC: QC ≥ 60 box, `qc.csv` (P3), `decision.md` (P2) | P3, P2 |

Ba máy làm từ xa: mỗi máy giữ task gốc của hai lô ở vòng 2 (P1: lo5, lo6 · P2: lo1, lo2 · P3: lo3, lo4); máy của P1 là máy chung. Vòng 3 xác minh bằng task riêng tạo từ cùng `cvat.zip` và đẩy tệp đã sửa vào. Mỗi người ghi một quyết định mình đã đổi sau khi mở box, đưa vào slide 4.
