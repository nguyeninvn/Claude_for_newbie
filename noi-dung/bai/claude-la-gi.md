---
tieu-de: Claude là gì, và không phải là gì
tom-tat: Hiểu đúng về Claude trong vài phút: nó là ai, làm được gì, và vì sao không nên dùng nó như một ô tìm kiếm.
thoi-luong: 8
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["claude", "anthropic", "trợ lý AI", "chatbot", "giới thiệu", "là gì"]
---

> [!success]
> - Nói được Claude là gì bằng một câu.
> - Phân biệt được Claude với công cụ tìm kiếm.
> - Biết Claude giỏi gì, yếu gì để dùng cho đúng việc.

## Một trợ lý biết đọc, viết và làm việc

Claude là trợ lý trí tuệ nhân tạo do công ty Anthropic tạo ra. Về bản chất, Claude là một **mô hình ngôn ngữ lớn**: một chương trình đã “đọc” lượng văn bản khổng lồ để học cách hiểu và viết ngôn ngữ của con người.

Điểm khác với phần mềm quen thuộc là bạn không phải học nút bấm hay công thức. Bạn ==mô tả điều mình cần bằng lời thường==, giống như nhờ một đồng nghiệp, và Claude trả lời cũng bằng lời thường. Claude hiểu và viết được tiếng Việt.

```trung-tam
tieu-de: Claude đứng giữa bạn và những thứ bạn cần xử lý
tam: Claude
Lời nhờ của bạn | Viết bằng lời thường, tiếng Việt hay tiếng Anh đều được
Tệp và hình ảnh | PDF, Word, Excel, ảnh chụp màn hình
Ứng dụng của bạn | Gmail, Lịch, Drive... khi bạn cho phép kết nối
Kiến thức đã học | Những gì mô hình học được trong quá trình huấn luyện
Trang web | Thông tin mới, khi Claude cần tra cứu
Sản phẩm trả về | Câu trả lời, tài liệu, bảng tính, slide, trang web nhỏ
```

## Claude làm được những việc gì

- **Viết và sửa**: email, báo cáo, bài đăng, thư xin việc, cả truyện và kịch bản.
- **Giải thích và dạy**: biến một khái niệm khó thành lời dễ hiểu, theo đúng trình độ của bạn.
- **Tóm tắt**: rút một tài liệu dài, một cuộc họp, một cuốn sách thành vài ý chính.
- **Phân tích**: đọc bảng số liệu, biểu đồ, ảnh chụp và chỉ ra điều đáng chú ý.
- **Động não**: gợi ý tưởng, phản biện, nhìn vấn đề từ góc khác.
- **Dịch**: giữa tiếng Việt, tiếng Anh và nhiều ngôn ngữ khác.
- **Lập trình**: viết, giải thích và sửa mã.
- **Làm trọn một việc nhiều bước**: tự tìm web, đọc tệp, chạy mã rồi trả về một tệp hoàn chỉnh. Phần 4 của kho này nói kỹ về khả năng đó.

## Claude không phải là công cụ tìm kiếm

Người mới hay gõ vài từ khóa như đang dùng Google. Dùng vậy thì phí, vì hai công cụ làm hai việc khác nhau.

| | Công cụ tìm kiếm | Claude |
|---|---|---|
| Bạn đưa vào | Vài từ khóa | Một lời nhờ đầy đủ, có bối cảnh |
| Bạn nhận về | Danh sách trang web để tự đọc | Câu trả lời hoặc sản phẩm đã soạn sẵn |
| Muốn chỉnh | Tìm lại từ đầu | Nói tiếp: “ngắn hơn”, “thêm ví dụ”, “sửa giọng văn” |
| Rủi ro chính | Gặp trang kém chất lượng | Có thể trả lời sai mà giọng vẫn rất tự tin |

```hoi-thoai
tieu-de: Cùng một nhu cầu, hai cách hỏi
ban: bánh mì chuyển ngữ
claude: Bạn muốn mình làm gì với cụm này? Dịch “bánh mì” sang ngôn ngữ nào đó, hay giải thích vì sao từ “banh mi” có mặt trong từ điển tiếng Anh?
ban: Mình sắp đón một bạn người Pháp đến Sài Gòn 2 ngày. Gợi ý giúp mình 5 món ăn sáng nên dẫn bạn ấy đi thử, mỗi món một câu giải thích bằng tiếng Pháp đơn giản để mình đọc cho bạn ấy nghe.
claude: Đây là 5 món hợp với người lần đầu đến Sài Gòn:

1. **Bánh mì thịt**: *Un sandwich vietnamien croustillant, héritage de la baguette française.*
2. **Phở bò**: *Une soupe de nouilles au bœuf, parfumée aux herbes fraîches.*

Bạn có muốn mình thêm cách phát âm tên món cho bạn ấy không?
```

## Ba điều cần nhớ ngay từ đầu

1. **Claude có thể sai.** Nó viết ra câu trả lời nghe hợp lý chứ không tra sổ. Việc quan trọng thì phải kiểm chứng, xem bài [[khi-claude-sai]].
2. **Kiến thức của Claude có mốc thời gian.** Các mô hình hiện nay học tới khoảng {{dk:kien-thuc.moc}}. Chuyện mới hơn thì Claude cần tìm web mới biết.
3. **Mỗi cuộc trò chuyện là một mặt bàn riêng.** Claude chỉ thấy những gì nằm trong cuộc trò chuyện đang mở, cộng với phần trí nhớ bạn cho phép. Bài [[claude-hoat-dong-the-nao]] giải thích vì sao.

> [!todo]
> Mở Claude và gõ đúng câu này: *“Mình là người mới dùng Claude. Hãy hỏi mình 3 câu về công việc và sở thích, rồi gợi ý 5 việc cụ thể bạn có thể giúp mình trong tuần này.”* Trả lời 3 câu hỏi và đọc gợi ý.

```trac-nghiem
? Câu nào mô tả đúng nhất về Claude?
- Một công cụ tìm kiếm kiểu mới, trả về danh sách trang web
* Một trợ lý AI hiểu lời nhờ bằng ngôn ngữ thường và soạn câu trả lời hoặc sản phẩm
- Một cuốn bách khoa luôn đúng và luôn cập nhật
> Claude soạn câu trả lời dựa trên những gì đã học và những gì bạn đưa vào. Nó không phải danh bạ trang web, và cũng không đảm bảo luôn đúng.
? Bạn hỏi Claude về một sự kiện vừa xảy ra tuần trước. Điều gì đúng?
- Claude chắc chắn biết vì nó học mọi thứ trên mạng
- Claude không bao giờ trả lời được
* Claude cần tìm web mới có thông tin, vì kiến thức đã học dừng ở một mốc thời gian
> Mô hình có mốc kiến thức. Với chuyện mới, hãy để Claude tìm web và xem nguồn nó dẫn.
```

## Nguồn tham khảo

- [Get started with Claude](https://support.claude.com/en/articles/8114491-get-started-with-claude), trung tâm trợ giúp của Claude
- [What are some things I can use Claude for?](https://support.claude.com/en/articles/7996845-what-are-some-things-i-can-use-claude-for)
- [How up-to-date is Claude's training data?](https://support.claude.com/en/articles/8114494-how-up-to-date-is-claude-s-training-data)
