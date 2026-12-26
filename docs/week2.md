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

## Nhận xét
- EDA: Tỷ lệ đăng ký trên train là [..]%, dữ liệu mất cân bằng nên không dùng accuracy để kết luận. Nghề có tỷ lệ đăng ký cao nhất là [..], thấp nhất là [..]. Đây là tương quan quan sát được, chưa phải quan hệ nhân quả.
- Baseline: "Tất cả âm tính" đạt accuracy [..] nhưng recall và F1 bằng 0, tức là không tìm được khách hàng nào đăng ký. Gọi ngẫu nhiên 20% khách đạt precision [..], recall [..]. Mô hình chính cần vượt mức này ở cùng tỷ lệ gọi.
- Tỷ lệ đăng ký của train là [..]%, của validation là [..]%. [Chênh lệch nhiều / không đáng kể], cần lưu ý khi chọn ngưỡng và diễn giải kết quả.
