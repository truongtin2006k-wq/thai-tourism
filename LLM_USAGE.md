# Nhật ký sử dụng công cụ LLM (`LLM_USAGE.md`)


---

## 1. Lập kế hoạch phân tích tổng thể & Đối chiếu tiêu chí đánh giá
- **Công cụ sử dụng:** Claude
- **Nội dung đã hỏi:** Hướng dẫn lộ trình các bước phân tích bài toán từ đầu đến cuối, các bước tiền xử lý dữ liệu chuẩn mực, cũng như rà soát và kiểm tra tính phù hợp của 2 câu hỏi nghiên cứu so với bộ tiêu chí đánh giá của đồ án.
- **Cách sử dụng / điều chỉnh:** Dùng làm khung sườn định hướng cho toàn bộ notebook; tự điều chỉnh câu hỏi nghiên cứu sao cho bám sát đặc thù bộ dữ liệu du lịch Thái Lan và tự kiểm chứng từng tiêu chí trong quá trình thực hiện.

## 2. Tiền xử lý dữ liệu & Kỹ thuật thao tác Pandas (`make_wide`, `assign`, toán tử gán hợp, xử lý giá trị 0)
- **Công cụ sử dụng:** Claude, Gemini
- **Nội dung đã hỏi:** Cách chuyển đổi bảng dữ liệu dạng `long` sang `wide` (`make_wide`), kiểm tra tính toàn vẹn của dữ liệu (trùng khóa `date` và `province_en`, kiểm tra `NaN`); cách sử dụng toán tử gán hợp (`|=`, `&=`, `+=`,...) và hàm `.assign()` trong Pandas theo chuỗi lệnh (method chaining); cách kiểm tra, phân loại và xử lý các dòng chứa giá trị bằng `0`.
- **Cách sử dụng / điều chỉnh:** Áp dụng để viết mã nguồn ngắn gọn, sạch sẽ khi tạo biến phái sinh; tự đối chiếu các dòng bằng `0` với bối cảnh đại dịch COVID-19 và ghi chú nguồn gốc dữ liệu (`-` từ workbook MOTS) để quyết định giữ nguyên thay vì xóa bỏ tùy tiện.

## 3. Biến đổi dữ liệu dạng rộng sang dạng dài theo phân khúc (`cell_table`, `pd.concat`)
- **Công cụ sử dụng:** Gemini
- **Nội dung đã hỏi:** Ý nghĩa của biến `seg`, tác dụng của hàm `cell_table(metric)` khi chuyển dữ liệu từ dạng rộng sang dạng dài theo từng phân khúc (`thai`, `foreign`), cách hoạt động của `pd.concat` (`axis`, `ignore_index`, nối dọc/ngang).
- **Cách sử dụng / điều chỉnh:** Dùng lời giải thích để hiểu rõ cơ chế xếp chồng các bảng con (`d_thai`, `d_foreign`) và kiểm tra kích thước đầu ra (`2 * len(j)`). Tự kiểm tra kiểu dữ liệu của cột giá trị, đối chiếu theo khóa khi ghép bảng và viết lại code chuyển đổi phù hợp với cấu trúc dữ liệu của bài.

## 4. Kiểm tra dữ liệu năm 2019 và ánh xạ vùng miền (`REG`)
- **Công cụ sử dụng:** Gemini
- **Nội dung đã hỏi:** Cách hoạt động của vòng lặp kiểm tra giá trị bằng `0` và giá trị dương nhỏ nhất năm 2019 trên từng chỉ số (`visitors`, `revenue`), cũng như cấu trúc và tác dụng của `REG` (ánh xạ `province_en` sang `region`).
- **Cách sử dụng / điều chỉnh:** Sử dụng kiến thức để đọc kết quả kiểm tra số liệu bằng `0` và xác nhận số lượng tỉnh/vùng của bộ dữ liệu; tự đối chiếu thêm với cờ `zero_suspect` và viết các câu lệnh kiểm tra/nhận xét theo mục tiêu phân tích riêng.

## 5. Xây dựng cặp bảng pivot so sánh và chỉ số hiệu chỉnh (`build_pair`, `raw` vs `adj`)
- **Công cụ sử dụng:** Gemini
- **Nội dung đã hỏi:** Tác dụng và từng bước xử lý của hàm `build_pair(metric, year, ...)` khi tạo hai ma trận `P0` và `P1`, cách lọc đồng thời ở cả hai năm theo `(province_en, month)` khi bật `drop_prelim` hoặc `drop_suspect`, ý nghĩa kích thước kỳ vọng `77 × 18`; phương pháp tính trọng số toàn quốc để loại bỏ thiên lệch cơ cấu và viết hàm `point_table`.
- **Cách sử dụng / điều chỉnh:** Dùng phần giải thích để hiểu logic đồng bộ cột/dòng giữa `P0` và `P1` và kiểm soát biến nhiễu cấu trúc (tiêu chí D4); tự kiểm tra trường hợp kích thước thực tế lệch khỏi `77 × 18` và tự viết phần phân tích/nhận xét dựa trên kết quả đầu ra.

## 6. Kiểm định thống kê và định lượng độ bất định (Cluster Bootstrap & Kruskal–Wallis)
- **Công cụ sử dụng:** Gemini
- **Nội dung đã hỏi:** Cách triển khai thuật toán `bootstrap` theo cụm tỉnh (`province_en`) để tính khoảng tin cậy 95%, phương pháp hiệu chỉnh Bonferroni khi so sánh nhiều cặp vùng, kết hợp kiểm định phi tham số Kruskal–Wallis và hệ số $\eta^2$ (epsilon-squared) ở cấp độ tỉnh.
- **Cách sử dụng / điều chỉnh:** Dùng để hiểu sâu hơn về logic định lượng độ bất định (D5); đối chiếu kết quả thực tế để viết phần kết luận một cách khách quan, khoa học (ghi nhận trường hợp chưa đủ ý nghĩa thống kê).

## 7. Phân rã phân khúc khách (`foreign` vs `thai`) để giải thích thứ hạng
- **Công cụ sử dụng:** Gemini
- **Nội dung đã hỏi:** Cách viết đoạn code nhóm và phân rã chỉ số phục hồi 2025/2019 theo từng phân khúc (`foreign` và `thai`), tính toán tỷ trọng toàn quốc năm 2019 nhằm giải thích nguyên nhân dẫn đến sự đảo chiều thứ hạng và mức tăng trưởng đột biến của các vùng (như vùng Northeast).
- **Cách sử dụng / điều chỉnh:** Dùng làm cơ sở lập luận để giải thích phần kết quả bất ngờ trong báo cáo, hiểu rõ tác động của trọng số phân khúc đối với kết quả tổng hợp của từng vùng.

## 8. Trực quan hóa quỹ đạo phục hồi (`traj`) & Thiết kế slide thuyết trình
- **Công cụ sử dụng:** Gemini, Claude
- **Nội dung đã hỏi:** Cách tạo bảng quỹ đạo `traj` qua các năm `2020–2026` bằng `build_pair` và `point_table`, ý nghĩa các đường tham chiếu `1.0` và `0.9` trên biểu đồ so sánh `visitors` và `revenue` (tháng 1–9, mốc `2019 = 1`); cách thiết kế biểu đồ mức độ phục hồi và cấu trúc nội dung cho slide thuyết trình tổng kết dự án.
- **Cách sử dụng / điều chỉnh:** Dùng để hiểu cách sắp xếp trục thời gian, chú thích biểu đồ và dàn ý thuyết trình; tự kiểm tra các giới hạn dữ liệu (tháng 1–9, số liệu sơ bộ năm 2026), tự tinh chỉnh biểu đồ và biên tập toàn bộ nội dung diễn giải trên báo cáo cũng như slide.

## 9. Cách sử dụng Scikit-Learn (`sklearn`) trong học máy & tiền xử lý
- **Công cụ sử dụng:** Claude, Gemini
- **Nội dung đã hỏi:** Cấu trúc chuẩn để xây dựng một pipeline học máy hoặc mô hình dự báo với thư viện `scikit-learn` (gồm cách chia tập huấn luyện/kiểm tra `train_test_split`, chuẩn hóa dữ liệu `StandardScaler`, khởi tạo mô hình, phương thức `.fit()`, `.predict()` và đánh giá kết quả).
- **Cách sử dụng / điều chỉnh:** Dùng làm tài liệu tham khảo nhanh để áp dụng chuẩn hóa code khi thực hiện các tác vụ dự báo hoặc phân cụm (nếu có trong mở rộng dự án); tự kiểm tra tính tương thích của dữ liệu đầu vào dạng bảng Pandas.

## 10. Giải thích chỉ số đánh giá Sai số tuyệt đối trung bình (`MAE`)
- **Công cụ sử dụng:** Claude, Gemini
- **Nội dung đã hỏi:** Ý nghĩa toán học, công thức và ưu/nhược điểm của **MAE (Mean Absolute Error)** trong việc đánh giá hiệu năng các mô hình hồi quy (Regression), cách so sánh MAE với MSE/RMSE.
- **Cách sử dụng / điều chỉnh:** Dùng để hiểu rõ bản chất trực quan của MAE (độ lệch tuyệt đối trung bình tính theo đơn vị gốc của biến mục tiêu, ít bị chi phối bởi các điểm ngoại lai/outliers hơn RMSE); tự áp dụng vào việc lựa chọn metric đánh giá phù hợp cho bài toán thực tế.

---

## Cam kết minh bạch và giải trình
- Mọi dòng code và kết quả trong bài nộp đều đã được đọc hiểu, kiểm chứng và có thể giải thích trực tiếp trong buổi Q&A.
- Các đoạn mã/thông tin tham khảo ngắn (nếu có) đều được ghi nguồn rõ ràng.