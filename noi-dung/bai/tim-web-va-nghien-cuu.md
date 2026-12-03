---
tieu-de: Tìm web, suy nghĩ sâu, Research: khi nào dùng gì
tom-tat: Ba cách để Claude đi xa hơn kiến thức có sẵn. Chọn đúng cách thì nhanh hơn và đỡ tốn hạn mức.
thoi-luong: 8
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["tìm web", "web search", "research", "nghiên cứu sâu", "deep research", "suy nghĩ", "nguồn", "trích dẫn"]
---

> [!success]
> - Phân biệt ba chế độ: tìm web, suy nghĩ sâu và Research.
> - Biết bật Research và viết đề bài nghiên cứu.
> - Giữ thói quen mở nguồn ra kiểm tra.

## Ba chế độ, ba việc khác nhau

| | Tìm web | Suy nghĩ sâu | Research |
|---|---|---|---|
| **Làm gì** | Tra thông tin mới trên mạng | Lập luận kỹ hơn, không cần tra cứu | Tìm nhiều lượt nối tiếp nhau rồi viết báo cáo có dẫn nguồn |
| **Hợp với** | Thời tiết, tin tức, giá cả, thông tin về một công ty | Toán, logic, lập kế hoạch, phân tích một tài liệu | So sánh đối thủ, tổng quan một lĩnh vực, chuẩn bị một quyết định |
| **Thời gian** | Nhanh | Vừa | Thường mất vài phút |
| **Gói** | Mọi gói | Mọi gói | Gói trả phí |

```cay
{"tieu-de": "Việc này nên dùng chế độ nào?", "bat-dau": "q1", "nut": {
"q1": {"hoi": "Câu trả lời có phụ thuộc vào thông tin mới hoặc dễ thay đổi không (tin tức, giá, luật, phiên bản)?", "chon": [["Có", "q2"], ["Không", "q3"]]},
"q2": {"hoi": "Bạn cần một câu trả lời nhanh, hay một bản tổng hợp từ nhiều nguồn?", "chon": [["Trả lời nhanh", "web"], ["Tổng hợp nhiều nguồn", "research"]]},
"q3": {"hoi": "Việc này có cần nhiều bước suy luận không (tính toán, so sánh, lập kế hoạch)?", "chon": [["Có", "nghi"], ["Không, việc đơn giản", "thuong"]]},
"web": {"ket": "Dùng **tìm web**. Nói rõ trong lời nhờ: “hãy tìm trên web và dẫn nguồn”. Xong thì mở một, hai nguồn ra xem."},
"research": {"ket": "Dùng **Research** (gói trả phí). Viết đề bài rõ ràng: câu hỏi chính, phạm vi, loại nguồn muốn dùng, hình thức báo cáo."},
"nghi": {"ket": "Tăng **effort** hoặc bật **Thinking**, và dặn Claude nêu giả định rồi tự kiểm tra. Xem bài [[yeu-cau-suy-nghi]]."},
"thuong": {"ket": "Cứ hỏi bình thường với thiết lập mặc định. Không cần bật thêm gì."}
}}
```

## Tìm web

Nếu tài khoản của bạn đã có trải nghiệm mới của Claude, sẽ không còn công tắc bật tắt tìm web: Claude tự tìm khi thấy cần. Bạn vẫn nên nói rõ khi muốn chắc chắn:

- *“Tìm trên web giá vé tàu Hà Nội đi Đà Nẵng tuần tới.”*
- *“Kiểm tra trên trang chính thức xem tính năng này còn không.”*

Mỗi câu trả lời có tìm web đều kèm nguồn. Hãy mở nguồn ra xem trước khi tin.

## Research: giao một bài nghiên cứu

Research cho Claude chạy nhiều lượt tìm kiếm nối tiếp nhau. Lượt sau dựa trên điều tìm được ở lượt trước, soi câu hỏi từ nhiều góc, rồi viết thành báo cáo.

1. Bấm **nút dấu cộng** dưới ô nhập và chọn **Research**. Bạn cũng có thể gõ `/deep-research`.
2. Viết đề bài và gửi.
3. Chờ. Research thường mất vài phút và dùng hạn mức nhanh hơn trò chuyện thường.

Vài điều nên biết:

- Research dùng cả web lẫn các ứng dụng bạn đã kết nối, ví dụ Gmail, Lịch, Google Docs. Trên điện thoại, Research chỉ tìm trên web.
- Research chạy bằng mô hình Opus, bất kể bạn đang chọn mô hình nào trong cuộc trò chuyện.

```prompt
tieu-de: Đề bài cho một lượt Research
khi-dung: Đề bài càng rõ, báo cáo càng dùng được.
---
Hãy nghiên cứu: [câu hỏi chính, viết thành một câu].

Mục đích: mình cần kết quả này để [ra quyết định gì, viết cái gì].
Phạm vi: [thị trường Việt Nam, giai đoạn 2025 đến 2026, phân khúc...].
Nguồn ưu tiên: [báo cáo ngành, trang chính thức của doanh nghiệp, cơ quan nhà nước]. Tránh [diễn đàn, bài quảng cáo].
Báo cáo gồm: tóm tắt 5 dòng ở đầu, bảng so sánh, các điểm còn tranh cãi hoặc thiếu dữ liệu, và danh sách nguồn.
Nếu số liệu giữa các nguồn mâu thuẫn, hãy nêu cả hai và nói nguồn nào đáng tin hơn, vì sao.
```

## Kết hợp cho việc lớn

```luong
tieu-de: Một quy trình nghiên cứu gọn
Hỏi nhanh để định hướng | Tìm web vài câu, hiểu toàn cảnh
Viết đề bài Research | Câu hỏi, phạm vi, nguồn, hình thức
Đọc báo cáo, mở nguồn | Kiểm tra các con số quan trọng
Hỏi tiếp cho sâu | Yêu cầu đào thêm ở phần bạn cần
Chuyển thành sản phẩm | Slide, bản ghi nhớ, bảng so sánh
```

> [!warning]
> Có dẫn nguồn không có nghĩa là đúng. Nguồn có thể kém chất lượng, hoặc bị tóm tắt lệch ý. Với con số bạn sẽ đưa vào báo cáo, luôn mở trang gốc.

> [!todo]
> Hỏi Claude: *“Tìm trên web 3 thay đổi mới nhất của Claude trong tháng này, dẫn liên kết tới trang chính thức.”* Rồi so với trang [[cap-nhat]] của kho này.

```trac-nghiem
? Bạn cần giải một bài toán xác suất nhiều bước. Chế độ nào hợp nhất?
- Tìm web
* Suy nghĩ sâu (tăng effort)
- Research
> Bài toán cần lập luận, không cần thông tin mới trên mạng.
? Điều nào đúng về Research?
- Có ở gói Free
- Luôn chạy bằng mô hình bạn đang chọn
* Chạy nhiều lượt tìm kiếm nối tiếp và tốn hạn mức nhanh hơn trò chuyện thường
> Research cần gói trả phí, chạy bằng mô hình Opus và dùng nhiều hạn mức vì đọc rất nhiều nguồn.
```

## Nguồn tham khảo

- [When should I use web search, extended thinking, and research?](https://support.claude.com/en/articles/11095361-when-should-i-use-web-search-extended-thinking-and-research)
- [Use research on Claude](https://support.claude.com/en/articles/11088861-use-research-on-claude)
- [Claude Cowork and chat are one Claude](https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude) (vị trí mới của tìm web và Research)
