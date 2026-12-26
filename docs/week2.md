# Tuần 2: dữ liệu và baseline

## Cách chia 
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

### EDA (chỉ trên train, 27.126 dòng)
- Tỷ lệ đăng ký là 5,04%, dữ liệu mất cân bằng mạnh nên không dùng accuracy để kết luận.
- Theo nghề, student (6,5%) và unemployed (6,3%) cao nhất; unknown (2,6%) và housemaid (3,6%) thấp nhất. Chênh lệch nhỏ và nhóm student chỉ có 170 dòng.
- Theo tháng, tháng 10 đạt 61,2% nhưng chỉ có 80 dòng, chưa thể coi là quy luật ổn định. Tháng 5 nhiều cuộc gọi nhất (7.957) nhưng tỷ lệ thấp nhất (3,2%).
- poutcome có 97,17% và contact có 47,04% giá trị unknown. Nhóm poutcome = success đạt 13,2% nhưng chỉ có 38 dòng.
- Train chỉ gồm các tháng 5, 6, 7, 8, 10, 11 và độ tuổi 20–61, nên mô hình có thể gặp giá trị chưa từng thấy ở giai đoạn sau.

### Baseline (trên validation)
- "Tất cả âm tính" đạt accuracy 88,21% nhưng recall và F1 bằng 0, không tìm được khách hàng nào đăng ký.
- Gọi ngẫu nhiên 20% khách đạt precision 11,78%, recall 19,99%, F1 14,83%. PR-AUC ngẫu nhiên là 11,87%.
- Mô hình chính cần vượt các mức này ở cùng tỷ lệ gọi.

### Lệch phân bố
- Tỷ lệ đăng ký của validation (11,79%) cao hơn gấp đôi train (5,04%). Xác suất mô hình học từ train có thể thấp hơn thực tế, cần lưu ý khi chọn ngưỡng và diễn giải kết quả.
- Các quan hệ học được từ train có thể không giữ nguyên ở giai đoạn sau.
