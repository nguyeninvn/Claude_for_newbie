---
tieu-de: Projects: góc làm việc riêng cho từng chủ đề
tom-tat: Gom tài liệu, chỉ dẫn và các cuộc trò chuyện về cùng một việc vào một chỗ, để Claude không phải nghe giải thích lại từ đầu.
thoi-luong: 7
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["project", "dự án", "kho kiến thức", "knowledge", "chỉ dẫn", "instructions", "RAG"]
---

> [!success]
> - Hiểu Project gồm những gì.
> - Biết khi nào nên tạo Project thay vì trò chuyện rời.
> - Viết được chỉ dẫn cho một Project.

## Project giải quyết chuyện gì

Mỗi cuộc trò chuyện mới, Claude bắt đầu với mặt bàn trống. Nếu ngày nào bạn cũng phải dán lại cùng một tài liệu và nhắc lại cùng một yêu cầu, bạn cần **Project**: một không gian làm việc khép kín, có kho kiến thức và lịch sử trò chuyện riêng.

```trung-tam
tieu-de: Bên trong một Project
tam: Project
Kiến thức | Tài liệu, ghi chú, mã mà Claude dùng làm bối cảnh
Chỉ dẫn | Vai trò, giọng văn, quy tắc riêng của dự án
Các cuộc trò chuyện | Mọi trao đổi về chủ đề này nằm chung một chỗ
Trí nhớ riêng | Mỗi dự án nhớ những điều của riêng nó
```

Project có ở mọi gói. Gói Free tạo được tối đa {{dk:du-an.mien-phi}} dự án. Mỗi tệp trong dự án tối đa {{dk:tep.du-an}}.

## Khi nào nên tạo Project

- Bạn sẽ quay lại chủ đề này nhiều lần: một môn học, một khách hàng, một cuốn sách đang viết.
- Có tài liệu nền mà câu hỏi nào cũng cần tới.
- Bạn muốn Claude luôn giữ một vai trò hoặc một giọng văn cho việc này.

Ví dụ: *“Ôn thi IELTS”* (đề mẫu, bảng tiêu chí chấm, bài viết cũ), *“Cửa hàng của mình”* (bảng giá, chính sách đổi trả, giọng văn thương hiệu), *“Luận văn”* (đề cương, tài liệu tham khảo, quy định trình bày).

## Viết chỉ dẫn cho Project

Chỉ dẫn (project instructions) áp dụng cho mọi cuộc trò chuyện trong dự án đó.

```prompt
tieu-de: Chỉ dẫn mẫu cho Project “Cửa hàng của mình”
khi-dung: Dán vào ô chỉ dẫn của Project, sửa cho hợp với bạn.
---
Bạn là trợ lý của [tên cửa hàng], chuyên bán [mặt hàng] cho [nhóm khách].

Luôn dựa vào các tệp trong dự án: bảng giá, chính sách đổi trả, câu hỏi thường gặp. Nếu thông tin không có trong tệp, hãy nói rõ và đừng tự bịa giá hay chính sách.

Giọng văn: [thân thiện, xưng “shop” và gọi khách là “bạn”], câu ngắn, không dùng từ ngữ thổi phồng.

Khi mình nhờ viết tin nhắn trả lời khách, hãy đưa 2 phương án: một ngắn gọn, một chu đáo hơn.
```

## Kho kiến thức lớn

Kiến thức trong dự án phải vừa với cửa sổ ngữ cảnh. Với gói trả phí, khi kho gần đầy, Claude chuyển sang cách tra cứu thông minh (gọi là RAG): chỉ lấy ra phần liên quan tới câu hỏi thay vì đọc tất cả. Nhờ đó dự án chứa được nhiều hơn, tới khoảng 10 lần.

> [!tip] Tài liệu tốt cho kho kiến thức
> Ngắn, đúng trọng tâm, đặt tên tệp dễ hiểu. Một tệp “Bảng giá tháng 12.pdf” có ích hơn một tệp gộp 200 trang mọi thứ.

## Chia sẻ và phiên bản mới

- Ở gói Team và Enterprise, dự án chia sẻ được cho đồng nghiệp với quyền **Can view** hoặc **Can edit**.
- Anthropic đang thiết kế lại Projects. Một phiên bản mới đang ở giai đoạn beta cho gói Team và Enterprise, nên giao diện bạn thấy có thể khác đôi chút so với mô tả ở đây. Theo dõi trang [[cap-nhat]].

> [!todo]
> Tạo một Project cho việc bạn làm thường xuyên nhất. Thêm 2 hoặc 3 tài liệu nền, viết 4 dòng chỉ dẫn, rồi hỏi một câu mà trước đây bạn phải giải thích dài dòng.

```trac-nghiem
? Chỉ dẫn của Project áp dụng ở đâu?
- Mọi cuộc trò chuyện trong tài khoản
* Mọi cuộc trò chuyện bên trong dự án đó
- Chỉ cuộc trò chuyện đầu tiên
> Chỉ dẫn dự án có phạm vi là dự án. Muốn áp dụng cho mọi nơi thì dùng phần Instructions trong cài đặt, xem bài tiếp theo về cá nhân hóa.
? Gói Free tạo được bao nhiêu Project?
- Không tạo được
* Tối đa 5
- Không giới hạn
> Theo trang trợ giúp và bảng giá: gói Free được tối đa 5 dự án.
```

## Nguồn tham khảo

- [What are projects?](https://support.claude.com/en/articles/9517075-what-are-projects)
- [Retrieval augmented generation (RAG) for projects](https://support.claude.com/en/articles/11473015-retrieval-augmented-generation-rag-for-projects)
- [Upload files to Claude](https://support.claude.com/en/articles/8241126-upload-files-to-claude) (giới hạn tệp trong Project)
- [Projects redesigned: from folder to conversation](https://claude.com/blog/projects-redesigned), blog của Claude, 17/09/2026
