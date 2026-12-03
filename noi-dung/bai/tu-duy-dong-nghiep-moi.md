---
tieu-de: Coi Claude như một đồng nghiệp giỏi vừa vào làm
tom-tat: Thay đổi một cách nghĩ là đủ để câu trả lời khá lên rõ rệt, trước cả khi bạn học bất kỳ công thức nào.
thoi-luong: 7
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["prompt", "bối cảnh", "tư duy", "đồng nghiệp mới", "rõ ràng", "lý do"]
---

> [!success]
> - Hiểu vì sao lời nhờ ngắn cũn thường cho kết quả nhạt.
> - Biết bốn thứ một “đồng nghiệp mới” luôn cần.
> - Tập thói quen nói cả lý do, không chỉ nói yêu cầu.

## Prompt là gì

**Prompt** là lời nhờ bạn gõ cho Claude. Không có cú pháp bí mật nào cả. Thứ quyết định chất lượng câu trả lời là ==bạn cung cấp bao nhiêu hiểu biết về việc cần làm==.

## Phép thử “người mới vào làm”

Tài liệu hướng dẫn của Anthropic đưa ra một hình dung rất dễ nhớ: hãy coi Claude như một nhân viên mới rất giỏi nhưng ==chưa biết gì về bạn, công ty bạn và việc bạn đang làm==. Nếu bạn đưa lời nhờ đó cho một đồng nghiệp ít thông tin mà người ấy phải hỏi lại, thì Claude cũng đang thiếu thông tin y như vậy.

```so-sanh
chua-tot: Viết bài giới thiệu sản phẩm.
tot: Viết bài giới thiệu khoảng 120 chữ cho trang Facebook của tiệm mình về mẫu túi vải canvas mới, giá 189.000 đồng. Khách chủ yếu là sinh viên nữ. Giọng trẻ trung, không dùng từ “siêu phẩm”, kết bằng lời mời nhắn tin đặt hàng.
vi-sao: Bản đầu buộc Claude phải đoán sản phẩm gì, đăng ở đâu, cho ai đọc, dài bao nhiêu. Đoán thì ra bài chung chung.
```

## Bốn thứ người mới luôn cần

```luong
tieu-de: Trước khi gửi, tự hỏi bốn câu
Việc gì | Kết quả cụ thể bạn muốn cầm trong tay
Để làm gì | Mục đích và người sẽ đọc
Có gì trong tay | Tài liệu, số liệu, ví dụ bạn có
Thế nào là xong | Độ dài, hình thức, điều cần tránh
```

## Nói cả lý do

Một mệnh lệnh trơ trọi dễ bị làm theo một cách máy móc. Thêm lý do thì Claude tự suy ra được những trường hợp bạn chưa kịp dặn.

```so-sanh
chua-tot: Không dùng từ viết tắt.
tot: Bài này sẽ gửi cho khách hàng lớn tuổi, ít rành công nghệ. Vì vậy đừng dùng từ viết tắt và giải thích ngắn gọn các thuật ngữ.
vi-sao: Biết người đọc là ai, Claude còn tự chọn câu ngắn, ví dụ gần gũi và tránh tiếng Anh chen vào, dù bạn không dặn.
```

## Chưa biết cung cấp gì thì bảo Claude hỏi

```prompt
tieu-de: Để Claude phỏng vấn bạn trước
khi-dung: Dùng khi bạn có việc cần làm nhưng chưa biết nên đưa thông tin gì.
---
Mình cần [mô tả việc cần làm trong một câu].
Trước khi bắt tay vào làm, hãy hỏi mình tối đa 5 câu để có đủ thông tin làm thật tốt. Hỏi từng câu một, chờ mình trả lời rồi mới hỏi câu tiếp.
```

> [!todo]
> Lấy một lời nhờ gần đây bạn gõ cho Claude (hoặc cho đồng nghiệp). Viết lại, thêm đủ bốn thứ ở sơ đồ trên, gửi cho Claude và so sánh hai kết quả.

```trac-nghiem
? “Phép thử người mới vào làm” dùng để kiểm tra điều gì?
- Claude có đủ thông minh để làm việc này không
* Lời nhờ của mình đã đủ thông tin để một người chưa biết gì cũng làm được chưa
- Lời nhờ có đúng ngữ pháp không
> Nếu một đồng nghiệp ít thông tin đọc xong vẫn phải hỏi lại, Claude cũng đang thiếu chính những thông tin đó.
? Vì sao nên nói kèm lý do của một yêu cầu?
- Để prompt dài hơn, trông chuyên nghiệp hơn
- Vì Claude từ chối làm nếu không có lý do
* Vì biết lý do, Claude xử lý đúng cả những trường hợp bạn chưa dặn tới
> Lý do giúp Claude hiểu mục đích, từ đó tự suy ra cách làm phù hợp trong các tình huống tương tự.
```

## Nguồn tham khảo

- [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), tài liệu nền tảng Claude
- [Prompt engineering overview](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)
