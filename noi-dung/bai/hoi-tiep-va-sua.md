---
tieu-de: Hỏi tiếp, góp ý và sửa
tom-tat: Câu trả lời đầu tiên hiếm khi là bản tốt nhất. Kỹ năng thật sự nằm ở vài lượt góp ý sau đó.
thoi-luong: 7
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["hỏi tiếp", "góp ý", "sửa", "lặp", "phản biện", "nhiều phương án", "chuỗi prompt"]
---

> [!success]
> - Góp ý sao cho Claude sửa đúng chỗ, giữ đúng chỗ.
> - Biết xin nhiều phương án và nhờ Claude tự soát.
> - Biết chia việc lớn thành chuỗi bước nhỏ.

## Góp ý như một biên tập viên

Lời góp ý tốt có hai vế: ==giữ cái gì== và ==đổi cái gì==.

```so-sanh
chua-tot: Chưa hay lắm, viết lại đi.
tot: Giữ nguyên đoạn mở. Đoạn hai rút còn một nửa và thay ví dụ về bóng đá bằng một ví dụ về nấu ăn. Giọng bớt nghiêm đi một chút.
vi-sao: “Chưa hay” không cho biết hỏng ở đâu, nên Claude sẽ đổi lung tung, có khi làm mất luôn phần bạn đang thích.
```

## Bốn chiêu hỏi tiếp

```trung-tam
tieu-de: Bốn cách đẩy câu trả lời đi xa hơn
tam: Bản nháp đầu
Xin phương án | “Cho mình 3 cách mở bài khác nhau”
Xin phản biện | “Điểm yếu nhất của kế hoạch này là gì?”
Xin tự soát | “Đọc lại và sửa những chỗ chưa đạt yêu cầu ban đầu”
Đổi người đọc | “Viết lại cho người chưa biết gì về chủ đề”
```

```hoi-thoai
tieu-de: Nhờ Claude đóng vai người khó tính
ban: Đây là email mình định gửi xin tăng lương. Hãy đọc với con mắt của một trưởng phòng bận rộn và hơi khó tính, rồi nói thật 3 điểm khiến chị ấy muốn từ chối.
claude: Đọc ở vị trí người nhận, mình thấy 3 điểm dễ bị từ chối:

1. **Chưa có con số.** Bạn nói “đóng góp nhiều” nhưng không nêu kết quả cụ thể nào.
2. **Lý do xoay quanh nhu cầu cá nhân** (tiền thuê nhà tăng) thay vì giá trị bạn mang lại.
3. **Không có đề nghị rõ ràng.** Chị ấy không biết bạn muốn tăng bao nhiêu và từ khi nào.

Bạn muốn mình viết lại, bổ sung ba điểm này chứ?
ban: Có. Số liệu của mình: 2 dự án về đích sớm, doanh thu nhóm tăng 18% trong 6 tháng.
```

## Việc lớn: chia thành chuỗi

Đừng bắt một prompt gánh cả một việc lớn. Chia ra từng chặng, xem kết quả mỗi chặng rồi mới đi tiếp.

```luong
tieu-de: Chuỗi ba chặng cho mọi bài viết quan trọng
vong: Chưa đạt thì quay lại chặng 2
Dàn ý | Duyệt ý trước khi viết chữ nào
Bản nháp | Viết theo dàn ý đã duyệt
Soát theo tiêu chí | Đối chiếu yêu cầu ban đầu, liệt kê chỗ chưa đạt
Bản hoàn chỉnh | Sửa đúng các chỗ vừa liệt kê
```

```prompt
tieu-de: Nhờ Claude tự chấm bài của nó
khi-dung: Dùng sau khi đã có bản nháp, trước khi bạn đem đi dùng.
---
Hãy đóng vai một người biên tập khó tính và đọc lại bản bạn vừa viết.
Tiêu chí: [đúng yêu cầu ban đầu], [không có câu sáo rỗng], [số liệu khớp với tài liệu mình đưa].
Liệt kê những chỗ chưa đạt theo từng tiêu chí, sau đó đưa ra bản đã sửa.
```

## Khi nào nên bắt đầu lại

Sau ba, bốn lượt sửa mà vẫn lệch hướng thì thường lỗi nằm ở prompt đầu tiên. Lúc đó hãy mở cuộc trò chuyện mới, viết lại lời nhờ với những gì bạn vừa học được. Cách này nhanh hơn cố vá, và cũng đỡ tốn hạn mức.

> [!todo]
> Nhờ Claude viết một đoạn giới thiệu bản thân 80 chữ. Sau đó dùng cả bốn chiêu ở sơ đồ trên, mỗi chiêu một lượt.

```trac-nghiem
? Lời góp ý nào giúp Claude sửa đúng nhất?
- “Viết lại cho hay hơn”
* “Giữ đoạn đầu, rút đoạn hai còn 3 câu và bỏ từ ‘tuyệt vời’”
- “Bản này chưa ổn”
> Nói rõ giữ gì, đổi gì thì Claude sửa đúng chỗ và không làm hỏng phần đang tốt.
? Đã sửa bốn lượt mà kết quả vẫn lệch hướng. Nên làm gì?
- Sửa thêm vài lượt nữa
* Mở cuộc trò chuyện mới và viết lại lời nhờ ban đầu cho rõ hơn
- Đổi sang giọng gay gắt để Claude tập trung
> Khi nền móng lệch, vá tiếp thường chỉ tốn thêm thời gian và hạn mức.
```

## Nguồn tham khảo

- [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) (mục chuỗi prompt và tự kiểm tra)
- [Usage limit best practices](https://support.claude.com/en/articles/9797557-usage-limit-best-practices)
