---
title: "Project Brief – Đánh giá chiến dịch gửi tiền có kỳ hạn trước cuộc gọi"
subtitle: "Project 07 · Lớp 124241 · Nguyễn Ngọc Nam (12424023) và Lê Quang Linh ([MSSV])"
---

# 1. Bối cảnh và người dùng
Ngân hàng muốn ưu tiên khách hàng có khả năng quan tâm để giảm số cuộc gọi không phù hợp. Người dùng là nhân viên điều phối chiến dịch telemarketing. Mô hình chỉ hỗ trợ xếp thứ tự ưu tiên, không dùng để loại khách hàng khỏi dịch vụ.

# 2. Câu hỏi nghiên cứu
Với thông tin có trước khi gọi, mô hình phân loại có cải thiện precision/recall so với gọi ngẫu nhiên ở cùng tỷ lệ liên hệ không?

# 3. Đặc tả bài toán
- **Loại bài toán:** phân loại nhị phân mất cân bằng.
- **Đơn vị quan sát:** một dòng dữ liệu, ứng với một khách hàng được liên hệ trong chiến dịch.
- **Thời điểm dự đoán:** ngay trước cuộc gọi, khi đã có lịch gọi dự kiến (ngày, tháng, kênh).
- **Đầu vào:** thông tin khách hàng, lịch sử liên hệ, lịch gọi dự kiến. Loại `duration` vì chỉ biết sau cuộc gọi.
- **Đầu ra:** xác suất đăng ký và gợi ý ưu tiên theo ngưỡng.

# 4. Tiêu chí thành công (đề xuất, chốt trước khi xem test)
- PR-AUC đạt ít nhất 2 lần tỷ lệ lớp dương của tập đang đánh giá.
- Khi gọi 20% khách hàng có điểm cao nhất, recall ít nhất 35% (gọi ngẫu nhiên kỳ vọng 20%).
- Báo cáo precision, recall, F1 và confusion matrix tại ít nhất 3 ngưỡng.
- Pipeline chạy lại được trên máy khác; ứng dụng web và API hoạt động.

Không đạt thì báo cáo trung thực và phân tích nguyên nhân.

# 5. Dữ liệu
UCI Bank Marketing, tệp `bank-full.csv` (45.211 dòng), giấy phép CC BY 4.0, DOI 10.24432/C5K306.

# 6. Cách chia và đánh giá (đề xuất)
Tệp được sắp theo thời gian, nên chia theo thứ tự dòng: 60% train, 20% validation, 20% test. Chia ngẫu nhiên phân tầng chỉ dùng làm đối chiếu trên phần train và validation. Chọn mô hình và ngưỡng trên validation; test mở một lần.

# 7. Phạm vi sản phẩm
Logistic Regression (chính), cây quyết định nông (so sánh); web 3 màn hình và API `POST /api/score`. Phần mở rộng (mô phỏng chi phí) chỉ làm khi phần cốt lõi đã xong.

# 8. Rủi ro chính
- **Rò rỉ dữ liệu:** loại `duration`; mọi bước tiền xử lý chỉ fit trên train.
- **Lệch phân bố theo thời gian:** tỷ lệ đăng ký giữa các tập có thể khác nhau nhiều; cần báo cáo tỷ lệ của từng tập.
- **Mất cân bằng lớp:** không kết luận bằng accuracy.
- **Chênh lệch giữa các nhóm:** kiểm tra theo tuổi và nghề.
- **Dữ liệu cũ, từ một ngân hàng Bồ Đào Nha (2008–2010):** không suy rộng sang bối cảnh khác.

# 9. Phân công ban đầu
| Việc | Phụ trách | Kiểm tra chéo |
|---|---|---|
| Dữ liệu, EDA | Nam | Linh |
| Baseline, đánh giá | Linh | Nam |
| Mô hình chính | Nam | Linh |
| API, giao diện | Linh | Nam |
| Báo cáo, slide | Cả hai | Cả hai |
