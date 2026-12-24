# Kế hoạch baseline (chạy ở tuần 2)
Gọi p là tỷ lệ lớp dương của tập đánh giá.

| Baseline | Cách làm | Kết quả kỳ vọng |
|---|---|---|
| Tất cả âm tính | dự đoán "no" cho mọi dòng | accuracy = 1 - p, recall = 0, F1 = 0 |
| Gọi ngẫu nhiên | chọn ngẫu nhiên k% khách, k bằng tỷ lệ gọi của mô hình | precision ≈ p, recall ≈ k, PR-AUC ≈ p |

- Gọi ngẫu nhiên: lặp 100 seed (0–99), báo trung bình và độ lệch chuẩn.
- Mức k đánh giá: 10%, 20%, 30%.
- Dùng cùng cách chia với mô hình chính; so sánh trên validation, test chỉ dùng ở lần cuối.
