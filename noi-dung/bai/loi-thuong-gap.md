---
tieu-de: Mười lỗi người mới hay mắc
tom-tat: Danh sách kiểm tra nhanh. Thấy mình ở dòng nào thì sửa dòng đó, kết quả sẽ khá lên ngay.
thoi-luong: 7
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["lỗi", "sai lầm", "mẹo", "người mới", "prompt", "kiểm tra"]
---

> [!success]
> - Nhận ra mười lỗi phổ biến trong chính cách dùng của mình.
> - Có cách sửa cụ thể cho từng lỗi.

## Nhóm 1: lỗi khi viết lời nhờ

**1. Hỏi cộc lốc như gõ từ khóa.** Sửa: viết thành câu đầy đủ, có bối cảnh. Xem [[tu-duy-dong-nghiep-moi]].

**2. Không nói ai sẽ đọc.** Cùng một nội dung, viết cho sếp khác viết cho khách. Sửa: luôn thêm một câu về người đọc.

**3. Dồn năm việc vào một câu.** Sửa: đánh số từng việc, hoặc chia thành nhiều lượt.

```so-sanh
chua-tot: Đọc báo cáo này rồi tóm tắt và dịch sang tiếng Anh và làm slide và viết email gửi sếp nữa nhé.
tot: Mình cần 4 thứ từ báo cáo đính kèm, làm lần lượt và chờ mình duyệt từng thứ:
1. Tóm tắt 5 ý chính bằng tiếng Việt.
2. Bản dịch tiếng Anh của phần tóm tắt.
3. Dàn ý 6 slide.
4. Email 5 câu gửi sếp kèm bản tóm tắt.
vi-sao: Đánh số giúp Claude không bỏ sót, và bạn kiểm soát được từng chặng.
```

**4. Chỉ nói điều cấm.** Sửa: mô tả kết quả mong muốn. Xem [[dinh-dang-dau-ra]].

## Nhóm 2: lỗi khi trao đổi

**5. Chấp nhận ngay bản đầu tiên.** Sửa: góp ý ít nhất một lượt. Xem [[hoi-tiep-va-sua]].

**6. Góp ý mơ hồ kiểu “chưa hay”.** Sửa: nói rõ giữ gì, đổi gì.

**7. Dồn mọi chủ đề vào một cuộc trò chuyện dài bất tận.** Claude dễ lẫn, bạn tốn hạn mức. Sửa: mỗi chủ đề một cuộc trò chuyện, việc dài hơi thì dùng [[projects]].

## Nhóm 3: lỗi về lòng tin

**8. Tin tuyệt đối vào con số, tên riêng và trích dẫn.** Đây là những thứ Claude dễ bịa nhất. Sửa: yêu cầu nguồn và mở nguồn ra xem. Xem [[khi-claude-sai]].

**9. Hỏi chuyện thời sự mà không bật tìm web.** Sửa: nói rõ “hãy tìm trên web” với giá cả, tin tức, luật mới.

**10. Dán thông tin nhạy cảm không cần thiết.** Sửa: che tên, số tài khoản, số điện thoại trước khi dán. Xem [[nam-nguyen-tac-an-toan]].

## Nếu chỉ sửa được ba thứ

Hãy sửa theo thứ tự này, vì đây là ba thay đổi người mới thấy khác biệt rõ nhất:

1. **Thêm bối cảnh và người đọc** vào mọi lời nhờ (lỗi 1 và 2).
2. **Góp ý cụ thể**, đừng dừng ở bản đầu tiên (lỗi 5 và 6).
3. **Kiểm chứng con số và nguồn** trước khi đem đi dùng (lỗi 8 và 9).

## Phiếu tự soát trước khi gửi

```prompt
tieu-de: Nhờ Claude soát prompt của chính bạn
khi-dung: Dán prompt bạn định dùng vào chỗ ngoặc vuông.
---
Đây là prompt mình định gửi cho một trợ lý AI:

<prompt>
[dán prompt của bạn]
</prompt>

Hãy đóng vai một người mới vào làm, chưa biết gì về công việc của mình. Chỉ ra những chỗ bạn sẽ phải đoán vì thiếu thông tin, rồi viết lại prompt cho đầy đủ hơn. Chỗ nào cần mình bổ sung thì để trong ngoặc vuông.
```

> [!todo]
> Đọc lại ba prompt gần nhất của bạn. Đánh dấu xem mỗi prompt dính lỗi số mấy trong danh sách trên.

```trac-nghiem
? Trong các loại thông tin sau, loại nào cần kiểm chứng kỹ nhất?
- Cách diễn đạt một ý
* Con số, tên riêng, trích dẫn và đường dẫn
- Gợi ý bố cục bài viết
> Những chi tiết cụ thể, tra cứu được, là nơi mô hình dễ “điền cho hợp lý” nhất.
? Vì sao không nên dồn mọi chủ đề vào một cuộc trò chuyện?
- Vì Claude giới hạn số chủ đề
* Vì ngữ cảnh lẫn lộn làm giảm chất lượng và tốn hạn mức hơn
- Vì cuộc trò chuyện dài sẽ bị xóa
> Cuộc trò chuyện càng dài, mỗi lượt hỏi càng nặng, và các chủ đề cũ dễ ảnh hưởng tới câu trả lời mới.
```

## Nguồn tham khảo

- [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Usage limit best practices](https://support.claude.com/en/articles/9797557-usage-limit-best-practices)
