---
tieu-de: Dạy Claude hiểu bạn: ba tầng cá nhân hóa
tom-tat: Thay vì nhắc đi nhắc lại, hãy dặn một lần đúng chỗ. Bài này chỉ ba chỗ để dặn và chỗ nào hợp với điều gì.
thoi-luong: 6
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["cá nhân hóa", "instructions", "chỉ dẫn", "styles", "giọng văn", "cài đặt", "ngôn ngữ", "wellbeing", "nhắc nghỉ"]
---

> [!success]
> - Biết ba tầng cá nhân hóa và phạm vi của từng tầng.
> - Viết được phần chỉ dẫn chung cho tài khoản.
> - Biết chuyện gì đã xảy ra với tính năng Styles.

## Ba tầng, từ rộng tới hẹp

```bac
tieu-de: Dặn ở tầng nào thì có hiệu lực ở tầng đó
truc: Càng sang phải, phạm vi càng hẹp và càng chuyên
Instructions | Áp dụng cho mọi cuộc trò chuyện của bạn | Cả tài khoản
Chỉ dẫn của Project | Chỉ áp dụng trong một dự án | Một dự án
Skills | Bật lên khi một việc cụ thể cần tới | Từng loại việc
```

Ba tầng này dùng chung với nhau được. Ngoài ra còn có [[tri-nho]], thứ Claude tự ghi dần trong lúc trò chuyện.

## Tầng 1: Instructions cho cả tài khoản

1. Bấm vào tên viết tắt của bạn ở góc dưới bên trái, chọn **Settings**.
2. Vào **Your Claude**, tìm mục **Instructions**.
3. Viết những điều bạn muốn Claude luôn biết và luôn làm.

```prompt
tieu-de: Mẫu Instructions cho người mới
khi-dung: Dán vào mục Instructions trong Settings rồi sửa theo bạn. Ngắn thôi, mỗi dòng một ý.
---
Về mình: [nghề nghiệp, lĩnh vực]. Mình ở Việt Nam, dùng tiếng Việt.
Cách trả lời mình thích: đi thẳng vào ý chính, câu ngắn, có ví dụ cụ thể. Xưng “mình”, gọi “bạn”.
Khi dùng thuật ngữ tiếng Anh, giữ nguyên từ gốc và giải thích ngắn trong ngoặc ở lần đầu.
Khi không chắc về một thông tin, hãy nói rõ là không chắc.
Trước một việc lớn hoặc mơ hồ, hỏi lại mình 1 đến 3 câu rồi mới làm.
```

## Tầng 2 và 3

- **Chỉ dẫn của Project** dành cho bối cảnh riêng của một việc. Xem bài [[projects]].
- **Skills** dành cho cách làm một loại việc cụ thể, ví dụ “viết biên bản họp theo mẫu công ty”. Xem bài [[skills-va-plugins]].

## Styles đã chuyển thành Skills

Nếu bạn đọc các hướng dẫn cũ, bạn sẽ gặp tính năng **Styles** để chọn kiểu trả lời. Tính năng này đang được thay bằng Skills:

- Các kiểu có sẵn Concise, Explanatory và Formal bị gỡ bỏ.
- Kiểu **Learning** được giữ lại dưới dạng một skill. Cài bằng cách vào **Customize**, chọn **Skills**, bấm dấu cộng, chọn **Browse skills** rồi tìm “Learning”.
- Các style bạn tự tạo được chuyển tự động thành skill, ban đầu ở trạng thái tắt. Bật lại trong **Customize**, mục **Skills**.

Muốn có lại hiệu quả của Concise hay Formal, cách đơn giản nhất là viết điều đó vào Instructions.

## Vài thiết lập khác đáng xem

- **Ngôn ngữ và giao diện**: chọn ngôn ngữ ưa thích, nền sáng hoặc tối trong Settings.
- **Nhắc nghỉ và giờ yên tĩnh**: trong Settings, mục **Wellbeing**, bạn tự đặt lời nhắc nghỉ sau một lượng thời gian dùng mỗi ngày, và đặt khung giờ muốn hạn chế dùng. Đây là tính năng beta trên các gói cá nhân, không khóa cứng mà chỉ nhắc nhẹ.

> [!todo]
> Viết 4 đến 6 dòng Instructions cho tài khoản của bạn dựa trên mẫu ở trên. Mở một cuộc trò chuyện mới, hỏi một câu bất kỳ và xem cách trả lời đã đổi chưa.

```trac-nghiem
? Bạn muốn Claude luôn trả lời ngắn gọn ở mọi cuộc trò chuyện. Nên dặn ở đâu?
* Mục Instructions trong Settings
- Chỉ dẫn của một Project
- Nhắc lại ở đầu mỗi cuộc trò chuyện
> Instructions áp dụng cho toàn bộ tài khoản.
? Kiểu trả lời “Learning” của tính năng Styles cũ bây giờ ở đâu?
- Đã bị gỡ bỏ hoàn toàn
* Được giữ lại dưới dạng một skill, cài từ Browse skills
- Tự động bật cho mọi người
> Concise, Explanatory, Formal bị gỡ. Learning được giữ dưới dạng skill.
```

## Nguồn tham khảo

- [Understanding Claude's personalization features](https://support.claude.com/en/articles/10185728-understanding-claude-s-personalization-features)
- [Styles are moving to skills](https://support.claude.com/en/articles/10181068-styles-are-moving-to-skills)
- [Set break reminders and quiet hours](https://support.claude.com/en/articles/15672868-set-break-reminders-and-quiet-hours)
- [How to use Claude in your preferred language](https://support.claude.com/en/articles/10769299-how-to-use-claude-in-your-preferred-language)
