---
tieu-de: Claude làm gia sư riêng
tom-tat: Một người thầy kiên nhẫn, giảng lại bao nhiêu lần cũng được, theo đúng trình độ của bạn. Miễn là bạn để nó dạy chứ đừng để nó làm hộ.
thoi-luong: 8
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["học tập", "gia sư", "giảng bài", "tự học", "socratic", "learning", "học sinh", "sinh viên"]
---

> [!success]
> - Biết cách nhờ Claude dạy thay vì trả lời hộ.
> - Dùng được ba kiểu giảng: hạ trình độ, đặt câu hỏi gợi mở, kiểm tra ngược.
> - Cài được skill Learning.

## Dạy, đừng làm hộ

Hỏi “đáp án là gì” thì bạn có đáp án. Hỏi “dạy mình cách tự tìm ra” thì bạn có kiến thức. Khác biệt nằm hết ở cách bạn nhờ.

```so-sanh
chua-tot: Giải bài này: tìm x biết 2x + 6 = 14.
tot: Mình đang học giải phương trình bậc nhất. Đừng cho đáp án. Hãy hỏi mình từng bước một, mình trả lời, bạn sửa nếu sai và gợi ý nếu mình bí. Bài: 2x + 6 = 14.
vi-sao: Bản đầu cho bạn một con số để chép. Bản sau biến Claude thành người kèm, và chính bạn làm phần suy nghĩ.
```

## Ba kiểu giảng nên biết

```trung-tam
tieu-de: Ba cách nhờ Claude giảng một khái niệm
tam: Khái niệm khó
Hạ trình độ | “Giải thích như cho học sinh lớp 6, dùng ví dụ đời thường”
Hỏi gợi mở | “Đừng giảng, hãy hỏi để mình tự suy ra”
Kiểm tra ngược | “Mình sẽ giảng lại, bạn chỉ ra chỗ mình hiểu sai”
```

```hoi-thoai
tieu-de: Kiểu hỏi gợi mở
ban: Mình không hiểu vì sao trời có màu xanh. Đừng giảng ngay, hãy hỏi mình vài câu để mình tự nghĩ ra.
claude: Được. Câu đầu tiên: bạn đã bao giờ thấy ánh nắng đi qua lăng kính hay vòi phun nước chưa? Lúc đó ánh sáng trắng biến thành gì?
ban: Thành cầu vồng, nhiều màu.
claude: Đúng rồi, vậy ánh sáng mặt trời thật ra gồm nhiều màu trộn lại. Câu tiếp: nếu các màu này va vào những hạt rất nhỏ trong không khí, bạn đoán màu nào dễ bị hắt tung ra mọi hướng hơn, màu có bước sóng ngắn hay dài?
```

## Skill Learning

Claude có một skill tên **Learning**, biến nó thành người hướng dẫn thay vì người trả lời hộ. Cách cài:

1. Vào **Customize**, chọn **Skills**.
2. Bấm dấu cộng, chọn **Browse skills**.
3. Tìm “Learning” và cài, rồi bật nó trong cuộc trò chuyện.

## Một buổi học mẫu

```luong
tieu-de: Bốn chặng của một buổi tự học 30 phút
Nói mình đang ở đâu | Đã biết gì, đang vướng gì, học để làm gì
Nghe giảng theo trình độ | Yêu cầu ví dụ gần với đời sống của bạn
Tự giảng lại | Bạn nói lại bằng lời mình, Claude soát
Làm bài tập | Ba bài từ dễ tới khó, có chấm và giải thích
```

```prompt
tieu-de: Mở đầu một buổi học với gia sư Claude
khi-dung: Dùng cho bất kỳ môn nào. Nên đặt trong một Project riêng cho môn học.
---
Mình muốn học về [chủ đề]. Trình độ hiện tại: [mô tả thật ngắn]. Mình học để [mục đích].

Hãy làm gia sư của mình theo cách sau:
1. Hỏi mình 3 câu để biết mình đã hiểu tới đâu.
2. Giảng từng phần nhỏ, mỗi phần kèm một ví dụ đời thường.
3. Sau mỗi phần, hỏi mình một câu kiểm tra trước khi đi tiếp.
4. Không đưa đáp án ngay. Nếu mình sai, gợi ý để mình tự sửa.
Cuối buổi, tóm tắt những gì mình đã nắm và những gì cần ôn lại.
```

```prompt
tieu-de: Kiểm tra ngược: mình giảng, Claude soát
---
Mình sẽ giải thích [khái niệm] bằng lời của mình. Hãy đóng vai một giáo viên khó tính: chỉ ra chỗ mình hiểu sai, chỗ mình nói mơ hồ và chỗ mình bỏ sót. Đừng giảng lại toàn bộ, chỉ sửa đúng những chỗ đó.

Phần giải thích của mình: [viết ở đây]
```

> [!warning]
> Claude vẫn có thể giảng sai, nhất là với công thức, ngày tháng và chi tiết chuyên sâu. Hãy đối chiếu với sách giáo khoa hoặc giáo trình của bạn.

> [!todo]
> Chọn một khái niệm bạn từng học mà chưa bao giờ thật sự hiểu. Dùng prompt mở đầu buổi học ở trên và học trong 20 phút.

```trac-nghiem
? Lời nhờ nào giúp bạn học được nhiều nhất?
- “Cho mình đáp án bài này”
* “Đừng cho đáp án, hãy hỏi mình từng bước và sửa khi mình sai”
- “Viết hộ mình bài này”
> Bạn học được khi tự làm phần suy nghĩ. Claude đóng vai người kèm.
? “Kiểm tra ngược” nghĩa là gì?
- Claude ra đề cho bạn
* Bạn giảng lại bằng lời mình, Claude chỉ ra chỗ hiểu sai
- Bạn kiểm tra xem Claude có sai không
> Tự giảng lại là cách nhanh nhất để lộ ra những chỗ mình tưởng là hiểu.
```

## Nguồn tham khảo

- [Styles are moving to skills](https://support.claude.com/en/articles/10181068-styles-are-moving-to-skills) (cách cài skill Learning)
- [What are some things I can use Claude for?](https://support.claude.com/en/articles/7996845-what-are-some-things-i-can-use-claude-for)
- [Claude Academy](https://academy.claude.com/), có khóa AI Fluency dành cho học sinh, sinh viên
