---
tieu-de: Nói chuyện với Claude bằng giọng nói
tom-tat: Rảnh tay, rảnh mắt: hỏi và nghe trả lời bằng lời. Hợp để luyện nói, động não khi đi bộ hoặc hỏi nhanh lúc đang bận tay.
thoi-luong: 5
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["giọng nói", "voice", "voice mode", "nói", "đọc chính tả", "dictation", "apple watch", "rảnh tay"]
---

> [!success]
> - Biết bật chế độ giọng nói trên điện thoại và máy tính.
> - Chọn được giữa hai kiểu: rảnh tay và bấm để nói.
> - Biết những giới hạn hiện tại.

## Chế độ giọng nói là gì

Ở chế độ giọng nói (voice mode), bạn nói và Claude trả lời thành tiếng. Bạn chuyển qua lại giữa nói và gõ trong cùng một cuộc trò chuyện mà không mất ngữ cảnh. Tính năng có ở mọi gói và tính vào hạn mức sử dụng như trò chuyện thường.

## Bật ở đâu

| Thiết bị | Cách bật |
|---|---|
| **Điện thoại** | Chạm biểu tượng sóng âm cạnh micro, chọn một giọng rồi bắt đầu nói. Đây là nơi trải nghiệm tốt nhất |
| **Web và Claude Desktop** | Mở cuộc trò chuyện mới, bấm biểu tượng sóng âm ở góc dưới bên phải. Bấm **Stop** để kết thúc |
| **Apple Watch** | Trò chuyện bằng giọng nói ngay trên đồng hồ |

## Hai kiểu nói

```bac
tieu-de: Chọn kiểu theo chỗ bạn đang ngồi
Rảnh tay | Mặc định. Claude trả lời khi bạn ngừng một nhịp tự nhiên | Nơi yên tĩnh
Bấm để nói | Giữ nút trong lúc nói | Nơi ồn ào
```

## Tiếng Việt thì sao

Theo trang trợ giúp, các ngôn ngữ ngoài tiếng Anh đang ở giai đoạn beta. Bạn chọn ngôn ngữ nói trong **Settings**, phần **Capabilities**, mục **Voice**, dòng **Spoken language**. Hãy thử xem tiếng Việt đã có trong danh sách của bạn chưa và chất lượng ra sao.

## Dùng vào việc gì

- **Luyện nói ngoại ngữ**: nhờ Claude đóng vai người phỏng vấn, nhân viên khách sạn, bạn cùng lớp. Xem bài [[hoc-ngoai-ngu]].
- **Động não khi đi bộ**: nói ra ý tưởng, nhờ Claude hỏi ngược lại.
- **Hỏi nhanh lúc bận tay**: đang nấu ăn và cần đổi đơn vị đo, đang sửa xe và cần nhắc lại một bước.
- **Tập thuyết trình**: nói thử, rồi nhờ nhận xét về bố cục và độ rõ ràng.

Chế độ giọng nói cũng tìm được web và dùng được các ứng dụng đã kết nối như Gmail, Lịch, Google Docs, Slack. Gói Free kết nối được một công cụ, gói trả phí được nhiều hơn.

```prompt
tieu-de: Mở đầu một buổi luyện nói
khi-dung: Đọc to lời nhờ này khi bắt đầu, bằng thứ tiếng bạn muốn luyện hoặc bằng tiếng Việt.
---
Mình muốn luyện nói [tiếng Anh] trong 10 phút. Hãy đóng vai [nhân viên lễ tân khách sạn], mình là khách nhận phòng.
Nói chậm, câu ngắn. Sau mỗi lượt mình nói, hãy đáp lại tự nhiên trước, rồi sửa một lỗi quan trọng nhất của mình nếu có.
Cuối buổi, tóm tắt 3 điều mình cần luyện thêm.
```

## Giới hạn hiện tại

- Mô hình Fable chưa dùng được trong chế độ giọng nói.
- Tiếng ồn xung quanh có thể làm Claude tưởng bạn ngắt lời.
- Khi Claude dùng nhiều công cụ cùng lúc, câu trả lời có thể chậm lại.
- Một số nơi như Claude Code chỉ có **đọc chính tả** (dictation), tức biến lời nói thành chữ, chứ không có hội thoại bằng giọng nói.

> [!warning]
> Đừng thao tác với điện thoại khi đang lái xe. Và nhớ rằng người xung quanh nghe được cả câu hỏi lẫn câu trả lời.

> [!todo]
> Bật chế độ giọng nói trên điện thoại và dành 5 phút kể cho Claude nghe kế hoạch tuần tới của bạn. Nhờ nó hỏi lại những chỗ chưa rõ rồi tóm tắt thành danh sách việc.

```trac-nghiem
? Ở nơi ồn ào, kiểu nói nào hợp hơn?
- Rảnh tay
* Bấm để nói
- Không dùng được giọng nói
> Giữ nút khi nói giúp tránh việc tiếng ồn bị nhận nhầm thành lời của bạn.
? Chế độ giọng nói có tính vào hạn mức sử dụng không?
* Có, như trò chuyện thường
- Không, miễn phí hoàn toàn
- Chỉ tính với gói Free
> Trò chuyện bằng giọng nói dùng chung hạn mức với trò chuyện bằng chữ.
```

## Nguồn tham khảo

- [Use voice mode](https://support.claude.com/en/articles/11101966-use-voice-mode)
- [Use dictation on Claude Mobile](https://support.claude.com/en/articles/10065434-use-dictation-on-claude-mobile)
- [Release notes](https://support.claude.com/en/articles/12138966-release-notes) (Claude trên Apple Watch, 01/12/2026)
