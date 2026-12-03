---
tieu-de: Claude trong đời sống hằng ngày
tom-tat: Lên kế hoạch du lịch, nấu ăn từ thứ có sẵn, hiểu một tờ kết quả xét nghiệm, tính chuyện tiền bạc. Và những chỗ Claude chỉ nên là điểm bắt đầu.
thoi-luong: 7
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["đời sống", "du lịch", "nấu ăn", "sức khỏe", "tài chính cá nhân", "tiền bạc", "kế hoạch", "gia đình"]
---

> [!success]
> - Có prompt dùng ngay cho bốn việc đời thường.
> - Biết việc nào Claude làm tốt, việc nào chỉ nên tham khảo.

## Du lịch

```prompt
tieu-de: Lịch trình du lịch theo đúng kiểu của bạn
---
Lập lịch trình [3 ngày 2 đêm] ở [địa điểm] cho [2 người lớn, 1 trẻ 6 tuổi], đi vào [thời gian].
Ngân sách khoảng [số tiền], không tính vé máy bay. Nhà mình thích [ăn uống địa phương, ít leo trèo], không thích [chỗ quá đông].
Mỗi ngày: sáng, trưa, chiều, tối, kèm thời gian di chuyển ước tính giữa các điểm.
Hãy tìm trên web để kiểm tra giờ mở cửa và giá vé hiện tại, dẫn nguồn. Thông tin nào chưa kiểm tra được thì đánh dấu.
```

Giá vé, giờ mở cửa, tình hình thời tiết đổi liên tục. Hãy yêu cầu tìm web và tự kiểm tra lại trước khi đặt.

## Nấu ăn

```hoi-thoai
tieu-de: Từ ảnh tủ lạnh tới bữa tối
ban: [Đính kèm: ảnh chụp bên trong tủ lạnh]
Với những thứ trong ảnh, gợi ý 2 món cho bữa tối 3 người, nấu trong 30 phút. Nhà có trẻ nhỏ nên không cay.
claude: Mình thấy trong ảnh có trứng, cà chua, đậu phụ, một ít thịt băm và rau cải. Gợi ý hai món:

1. **Đậu phụ sốt cà chua thịt băm**: khoảng 20 phút.
2. **Canh cải nấu trứng**: khoảng 10 phút.

Có một hộp mình không nhìn rõ nhãn nên không dùng tới. Bạn muốn mình viết cách làm từng bước cho món thứ nhất chứ?
```

## Sức khỏe: để hiểu, không để tự chữa

Claude hữu ích khi bạn cần hiểu một thuật ngữ, chuẩn bị câu hỏi trước khi đi khám, hay đọc cho hiểu một tờ hướng dẫn.

```prompt
tieu-de: Chuẩn bị cho buổi khám
---
Mình sắp đi khám vì [triệu chứng, kéo dài bao lâu]. Mình không nhờ bạn chẩn đoán.
Hãy giúp mình:
1. Sắp xếp lại diễn biến triệu chứng thành các ý rõ ràng để kể cho bác sĩ.
2. Liệt kê những thông tin bác sĩ thường cần biết (thuốc đang dùng, tiền sử) để mình chuẩn bị.
3. Gợi ý 5 câu hỏi mình nên hỏi bác sĩ.
```

> [!warning]
> Claude không phải bác sĩ. Đừng dùng câu trả lời của nó để tự chẩn đoán, tự đổi liều thuốc hay trì hoãn việc đi khám. Trường hợp khẩn cấp, hãy gọi cấp cứu.

## Tiền bạc: thông tin, không phải lời khuyên đầu tư

Claude giúp tốt ở phần sắp xếp và tính toán: lập ngân sách, so sánh hai phương án trả góp, giải thích một thuật ngữ tài chính.

```prompt
tieu-de: So sánh hai phương án bằng con số
---
Mình đang cân nhắc giữa [phương án A] và [phương án B].
Số liệu: [thu nhập, khoản phải trả, lãi suất, thời hạn].
Hãy lập bảng so sánh tổng số tiền phải trả, số tiền mỗi tháng và phần lãi của từng phương án. Viết rõ công thức đã dùng để mình tự kiểm tra lại.
Nêu các giả định, và những điều bảng này chưa tính tới (phí, phạt trả trước, lạm phát).
Mình hiểu đây là thông tin tham khảo, không phải lời khuyên tài chính.
```

> [!info] Về tính năng Personal Finance
> Tháng 11/2026 Anthropic ra mắt Personal Finance, cho phép liên kết tài khoản ngân hàng, thẻ, khoản vay để hỏi Claude về chi tiêu của mình. Hiện tính năng này là bản beta chỉ có tại Mỹ, cho các gói Pro, Max và Ultra.

## Những việc lặt vặt khác

- Viết thư tay, lời chúc, lời phát biểu trong đám cưới.
- Giải thích một điều khoản trong hợp đồng thuê nhà (rồi vẫn nên hỏi người có chuyên môn).
- Lập danh sách đồ cần mang cho một chuyến đi.
- Hướng dẫn sửa một món đồ, kèm ảnh chụp chỗ hỏng.
- Lên kế hoạch tập luyện hoặc đọc sách theo tuần.

> [!todo]
> Chụp ảnh tủ lạnh nhà bạn tối nay và thử prompt nấu ăn. Sau đó thử lập ngân sách tháng tới bằng prompt so sánh.

```trac-nghiem
? Với câu hỏi về sức khỏe, Claude nên được dùng thế nào?
- Thay cho việc đi khám
* Để hiểu thông tin và chuẩn bị câu hỏi cho bác sĩ
- Để quyết định liều thuốc
> Claude giúp bạn hiểu và chuẩn bị. Chẩn đoán và điều trị là việc của người có chuyên môn.
? Khi nhờ Claude lập lịch trình du lịch, nên dặn thêm điều gì?
* Tìm trên web để kiểm tra giờ mở cửa, giá vé và dẫn nguồn
- Viết thật dài
- Không cần dặn gì thêm
> Giá và giờ mở cửa thay đổi thường xuyên, kiến thức sẵn có của mô hình dễ đã cũ.
```

## Nguồn tham khảo

- [What are some things I can use Claude for?](https://support.claude.com/en/articles/7996845-what-are-some-things-i-can-use-claude-for)
- [Introducing Personal Finance in Claude](https://claude.com/resources/articles/introducing-personal-finance-in-claude), 05/11/2026
- [Upload files to Claude](https://support.claude.com/en/articles/8241126-upload-files-to-claude)
