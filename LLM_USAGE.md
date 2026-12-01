# Nhật ký sử dụng công cụ LLM (`LLM_USAGE.md`)

Tài liệu này ghi lại các lần sử dụng công cụ LLM như một công cụ hỗ trợ học tập và giải thích khái niệm/hàm thư viện trong quá trình thực hiện bài phân tích dữ liệu du lịch Thái Lan (2019–2026). Toàn bộ phần phân tích, nhận định và kết luận do cá nhân thực hiện và chịu trách nhiệm giải trình trong phần Q&A.

---

## 1. Biến đổi dữ liệu dạng rộng sang dạng dài (`cell_table`, `pd.concat`)
* **Công cụ sử dụng:** Gemini
* **Nội dung đã hỏi:** Ý nghĩa của biến `seg`, tác dụng của hàm `cell_table(metric)` khi chuyển dữ liệu từ dạng rộng sang dạng dài theo từng phân khúc (`thai`, `foreign`), cách hoạt động của `pd.concat` (`axis`, `ignore_index`, nối dọc/ngang).
* **Cách sử dụng / điều chỉnh:** Dùng lời giải thích để hiểu rõ cơ chế xếp chồng các bảng con (`d_thai`, `d_foreign`) và kiểm tra kích thước đầu ra (`2 * len(j)`). Tự kiểm tra kiểu dữ liệu của cột giá trị, đối chiếu theo khóa khi ghép bảng và viết lại code chuyển đổi phù hợp với cấu trúc dữ liệu của bài.

## 2. Kiểm tra dữ liệu năm 2019 và ánh xạ vùng miền (`REG`)
* **Công cụ sử dụng:** Gemini
* **Nội dung đã hỏi:** Cách hoạt động của vòng lặp kiểm tra giá trị bằng `0` và giá trị dương nhỏ nhất năm 2019 trên từng chỉ số (`visitors`, `revenue`), cũng như cấu trúc và tác dụng của `REG` (ánh xạ `province_en` sang `region`).
* **Cách sử dụng / điều chỉnh:** Sử dụng kiến thức để đọc kết quả kiểm tra số liệu bằng `0` và xác nhận số lượng tỉnh/vùng của bộ dữ liệu; tự đối chiếu thêm với cờ `zero_suspect` và viết các câu lệnh kiểm tra/nhận xét theo mục tiêu phân tích riêng.

## 3. Xây dựng cặp bảng pivot so sánh năm gốc và năm so sánh (`build_pair`)
* **Công cụ sử dụng:** Gemini
* **Nội dung đã hỏi:** Tác dụng và từng bước xử lý của hàm `build_pair(metric, year, ...)` khi tạo hai ma trận `P0` và `P1`, cách lọc đồng thời ở cả hai năm theo `(province_en, month)` khi bật `drop_prelim` hoặc `drop_suspect`, và ý nghĩa kích thước kỳ vọng `77 × 18`.
* **Cách sử dụng / điều chỉnh:** Dùng phần giải thích để hiểu logic đồng bộ cột/dòng giữa `P0` và `P1` trước khi tính toán chỉ số so sánh; tự kiểm tra trường hợp kích thước thực tế lệch khỏi `77 × 18` và tự viết phần phân tích/nhận xét dựa trên kết quả đầu ra.

## 4. Trực quan hóa quỹ đạo phục hồi 2020–2026 (`traj`)
* **Công cụ sử dụng:** Gemini
* **Nội dung đã hỏi:** Cách tạo bảng quỹ đạo `traj` qua các năm `2020–2026` bằng `build_pair` và `point_table`, cùng ý nghĩa các đường tham chiếu `1.0` và `0.9` trên biểu đồ so sánh `visitors` và `revenue` (tháng 1–9, mốc `2019 = 1`).
* **Cách sử dụng / điều chỉnh:** Dùng để hiểu cách sắp xếp trục thời gian và chú thích biểu đồ; tự kiểm tra các giả định/giới hạn dữ liệu (như tháng 1–9 và số liệu sơ bộ năm 2026) và tự viết toàn bộ phần diễn giải quỹ đạo phục hồi trong báo cáo.

---

## Cam kết minh bạch và giải trình
* Mọi dòng code và kết quả trong bài nộp đều đã được đọc hiểu, kiểm chứng và có thể giải thích trực tiếp trong buổi Q&A.
* Các đoạn mã/thông tin tham khảo ngắn (nếu có) đều được ghi nguồn rõ ràng.

# nhap
 - cách sử dụng toán tử gán hợp, cách dùng hàm assign
 - cách đặt cờ để loại dòng chứa giá trị 0
 - Kiểm tra 2 câu hỏi