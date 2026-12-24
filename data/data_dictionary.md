# Data dictionary (schema)
| Biến | Kiểu | Đơn vị / giá trị | Vai trò | Có sẵn khi nào |
|---|---|---|---|---|
| age | số nguyên | năm | feature | trước gọi |
| job | phân loại | nghề nghiệp | feature, nhóm phân tích lỗi | trước gọi |
| marital | phân loại | hôn nhân | feature | trước gọi |
| education | phân loại | trình độ | feature | trước gọi |
| default | nhị phân | có nợ tín dụng quá hạn | feature | trước gọi |
| balance | số nguyên | EUR, số dư trung bình năm | feature | trước gọi |
| housing | nhị phân | có vay mua nhà | feature | trước gọi |
| loan | nhị phân | có vay cá nhân | feature | trước gọi |
| contact | phân loại | kênh liên hệ | feature | theo kế hoạch gọi (cần ghi giả định) |
| day | số nguyên | ngày trong tháng | feature | theo lịch gọi |
| month | phân loại | tháng | feature | theo lịch gọi |
| duration | số nguyên | giây | **LOẠI** (rò rỉ) | sau gọi |
| campaign | số nguyên | số lần liên hệ trong chiến dịch này, gồm lần này | feature | trước gọi |
| pdays | số nguyên | ngày từ chiến dịch trước; -1 = chưa từng liên hệ | feature | trước gọi |
| previous | số nguyên | số lần liên hệ trước chiến dịch này | feature | trước gọi |
| poutcome | phân loại | kết quả chiến dịch trước | feature | trước gọi |
| y | nhị phân | yes/no | target | sau chiến dịch |

Bộ dữ liệu không có cột ID. Giá trị `unknown` cần được xem như một dạng thiếu thông tin.
