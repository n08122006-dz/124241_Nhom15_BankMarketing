# Tuần 2: dữ liệu và baseline

## Cách chia (chờ GV xác nhận)
Theo thứ tự dòng trong `bank-full.csv` (tệp được sắp theo thời gian): 60% train, 20% validation, 20% test.
Lý do: mô phỏng việc huấn luyện trên quá khứ để dự đoán các cuộc gọi sau.

## Làm sạch
- Loại `duration` (chỉ biết sau cuộc gọi).
- Giữ `unknown` như một nhóm riêng.
- Giữ `pdays = -1` (chưa từng liên hệ).
- Không xóa ngoại lệ của `balance`, `campaign`; xem phân bố trong EDA.
- `row_id` chỉ để truy vết, không dùng làm feature.

## Kiểm tra rò rỉ
- [ ] Ba tập không trùng dòng và đúng thứ tự thời gian (`split.py` tự kiểm tra)
- [ ] Không còn cột `duration`
- [ ] EDA chỉ đọc train; baseline chỉ đọc validation
- [ ] Chưa dùng test cho bất kỳ quyết định nào

## Nhận xét (nhóm tự viết sau khi chạy)
- EDA:
- Baseline:
- Tỷ lệ đăng ký của train và validation khác nhau thế nào:
