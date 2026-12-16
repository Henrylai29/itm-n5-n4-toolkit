# ITM N5–N4 · Công cụ giáo dục cho lớp tiếng Nhật

**An open-source education project for Japanese language teachers.**
Compare vocabulary quiz attempts across two exports without uploading student data.
See [teaching and QA guides](SKILLS.md) for classroom workflows in Vietnamese.

Giáo viên đổi hệ thống lưu điểm có thể kiểm tra xem lượt làm bài nào bị thiếu,
bị trùng hoặc thay đổi điểm. Công cụ Python này được viết lại từ quy trình
đối chiếu kết quả IQ của lớp MINNA N5–N4. Mã Apps Script cũ không còn trong
bản bàn giao. Kho này chỉ gồm mã mới, bảng ví dụ giả lập và hướng dẫn đã biên soạn lại.

## Thực hành với hai bảng mẫu

Dùng Python 3.10 trở lên, không cần cài thêm thư viện.

    python3 reconcile.py before.csv after.csv
    python3 -m unittest -v

| Lượt nguồn | Kết quả | Cách kiểm tra |
|---|---|---|
| a | matched | Đổi về cùng múi giờ, hai lần ghi lệch đúng 120 giây và cùng 8/10 |
| b | score_differs | Mở bài gốc để kiểm tra vì 6/10 thành 7/10 |
| c | no_candidate | Kiểm tra cặp bài, giờ nộp và lớp trước khi kết luận mất điểm |

## Dùng tại trường

1. Tạo hai bản CSV UTF-8 trên máy, theo đúng tiêu đề mẫu. Mỗi tệp chỉ dùng cho
   một nhóm đã xác định. Dùng cùng mã ẩn danh cho một người ở hai tệp.
2. **attempt** là mã lượt riêng trong từng tệp. **learner** là mã học viên.
   **level** là N5 hoặc N4. **pair** là mã cặp bài, giữ nguyên số 0 đầu.
   **submitted** dùng ISO 8601 có độ lệch múi giờ. **correct** và **total**
   là số câu đúng và tổng số câu.
3. Chạy lệnh với đường dẫn hai tệp đặt ngoài thư mục Git. Công cụ chỉ đọc và in số đếm.
   Một lượt khớp khi cùng người, cấp độ, cặp bài, lệch tối đa 120 giây, liên kết
   duy nhất theo cả hai chiều và cùng kết quả.
4. Giữ riêng mã nguồn trùng (duplicate_source_id) và các trường hợp có nhiều
   cách ghép hoặc mã đích trùng (ambiguous). Chỉ số target_without_candidate đếm
   dòng đích không có ứng viên theo thời gian và nhóm, kể cả khi dòng khác bị trùng.

Không dùng kết quả để tự động ghi đè điểm. Công cụ chưa xử lý đổi mã học viên
hoặc đổi lớp. Khi báo lỗi, chỉ đính kèm ví dụ tự tạo. Giấy phép MIT.
