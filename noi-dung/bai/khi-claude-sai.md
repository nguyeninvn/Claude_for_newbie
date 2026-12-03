---
tieu-de: Khi Claude sai: ảo giác và cách kiểm chứng
tom-tat: Claude có thể bịa một cách rất thuyết phục. Bài này chỉ cách nhận ra, cách phòng và cách kiểm tra nhanh.
thoi-luong: 8
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["ảo giác", "hallucination", "bịa", "kiểm chứng", "nguồn", "trích dẫn", "sai", "tin cậy"]
---

> [!success]
> - Hiểu vì sao Claude có thể sai mà vẫn tự tin.
> - Thuộc năm tín hiệu cảnh báo.
> - Có quy trình kiểm chứng ba bước và các prompt giảm bịa.

## Ảo giác là gì

**Ảo giác** (hallucination) là khi mô hình tạo ra thông tin sai hoặc không có thật nhưng trình bày như thật. Nguyên nhân nằm ở cách nó hoạt động: Claude viết ra phần tiếp theo nghe hợp lý, chứ không tra một kho sự thật. Xem lại bài [[claude-hoat-dong-the-nao]].

Giọng văn tự tin không nói lên điều gì về độ chính xác.

## Năm tín hiệu nên dừng lại kiểm tra

1. **Con số quá tròn hoặc quá cụ thể** mà không kèm nguồn.
2. **Trích dẫn, tên sách, tên bài báo, điều luật.** Đây là loại dễ bị bịa nhất.
3. **Đường dẫn web** không đến từ một lượt tìm kiếm thật.
4. **Chuyện xảy ra sau mốc kiến thức** của mô hình (khoảng {{dk:kien-thuc.moc}}) khi Claude không tìm web.
5. **Chuyện rất hẹp hoặc rất địa phương**: quy định của một phường, lịch sử một công ty nhỏ.

## Phòng trước khi hỏi

```trung-tam
tieu-de: Bốn cách giảm bịa ngay từ lời nhờ
tam: Ít bịa hơn
Đưa tài liệu | Cho Claude đọc nguồn thật thay vì dựa vào trí nhớ
Bật tìm web | Với mọi thứ có thể đã thay đổi
Cho phép nói không biết | “Nếu không chắc, hãy nói là không chắc”
Yêu cầu trích dẫn | “Trích câu gốc trước khi kết luận”
```

```prompt
tieu-de: Chỉ dùng tài liệu mình đưa
khi-dung: Dùng khi cần câu trả lời bám sát một tài liệu cụ thể.
---
Chỉ trả lời dựa trên tài liệu đính kèm. Không dùng kiến thức bên ngoài.
Với mỗi ý, trích nguyên văn câu trong tài liệu làm căn cứ.
Nếu tài liệu không có thông tin, hãy viết “Tài liệu không đề cập” và dừng lại, đừng suy đoán.

Câu hỏi: [câu hỏi của bạn]
```

```prompt
tieu-de: Tách điều chắc và điều chưa chắc
khi-dung: Dùng cho câu hỏi kiến thức khi bạn không có tài liệu trong tay.
---
[Câu hỏi của bạn]

Khi trả lời, hãy chia làm ba phần:
1. Điều bạn khá chắc chắn.
2. Điều bạn không chắc hoặc có thể đã lỗi thời.
3. Những gì mình nên tự kiểm tra, và nên kiểm tra ở đâu.
```

## Kiểm chứng sau khi nhận

```luong
tieu-de: Ba bước, mất khoảng hai phút
Xin nguồn | “Tìm trên web và dẫn liên kết cho từng ý chính”
Mở nguồn | Đọc xem trang đó có thật sự nói như vậy không
Đối chiếu | Việc hệ trọng thì cần thêm một nguồn độc lập hoặc một người có chuyên môn
```

> [!warning] Hỏi lại “bạn có chắc không?” chưa phải là kiểm chứng
> Claude có thể đổi ý chỉ vì bạn tỏ ra nghi ngờ, kể cả khi lúc đầu nó đúng. Muốn chắc thì phải đối chiếu với nguồn bên ngoài.

## Những lĩnh vực phải thật cẩn thận

- **Sức khỏe**: dùng để hiểu thông tin và chuẩn bị câu hỏi cho bác sĩ, không dùng để tự chẩn đoán hay quyết định liều thuốc.
- **Pháp lý**: luật thay đổi và khác nhau theo từng nơi. Luôn xem văn bản gốc.
- **Tiền bạc**: Claude không phải chuyên gia tư vấn tài chính có giấy phép. Con số phải tự tính lại.

Nếu câu trả lời có vấn đề, bạn có thể bấm nút ngón tay cái chỉ xuống bên dưới câu trả lời để báo cho Anthropic.

> [!todo]
> Hỏi Claude về lịch sử trường cấp ba của bạn hoặc một quán ăn gần nhà, lúc không bật tìm web. Đếm xem có bao nhiêu chi tiết sai. Sau đó hỏi lại, lần này yêu cầu tìm web và dẫn nguồn.

```trac-nghiem
? Dấu hiệu nào KHÔNG giúp bạn đánh giá câu trả lời có đúng hay không?
* Giọng văn tự tin, trôi chảy
- Có dẫn nguồn mở ra đọc được
- Thông tin khớp với tài liệu bạn đưa
> Mô hình viết trôi chảy cả khi sai. Chỉ có nguồn và đối chiếu mới cho biết đúng sai.
? Bạn nghi một con số Claude đưa ra. Cách kiểm tra nào đáng tin nhất?
- Hỏi lại “bạn có chắc không?”
- Bấm tạo lại câu trả lời xem có ra số đó nữa không
* Yêu cầu nguồn, mở nguồn ra đọc và đối chiếu
> Hỏi lại hay tạo lại đều chỉ là hỏi cùng một mô hình. Kiểm chứng cần một nguồn độc lập.
```

## Nguồn tham khảo

- [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) (trích dẫn trước khi trả lời, đọc tệp trước khi nhận định)
- [How up-to-date is Claude's training data?](https://support.claude.com/en/articles/8114494-how-up-to-date-is-claude-s-training-data)
- [Create and edit files with Claude](https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude) (báo vấn đề bằng nút ngón tay cái chỉ xuống)
