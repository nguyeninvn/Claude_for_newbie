---
tieu-de: Viết báo cáo, đề xuất và tài liệu
tom-tat: Từ trang giấy trắng tới bản hoàn chỉnh qua ba chặng. Claude dựng khung, bạn giữ nội dung và phán đoán.
thoi-luong: 6
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["báo cáo", "đề xuất", "tài liệu", "viết", "tóm tắt điều hành", "claude docs", "soát lỗi", "biên tập"]
---

> [!success]
> - Viết được báo cáo theo quy trình dàn ý, nháp, soát.
> - Biết viết phần tóm tắt cho người bận.
> - Dùng được Claude Docs để viết cùng đồng đội.

## Ba chặng

```luong
tieu-de: Đừng nhờ viết cả bài trong một lượt
vong: Soát chưa đạt thì quay lại bản nháp
Dàn ý | Chốt ý chính và thứ tự trước
Bản nháp | Viết từng phần theo dàn ý đã duyệt
Soát | Theo tiêu chí: đúng, đủ, gọn, hợp người đọc
```

```prompt
tieu-de: Dàn ý báo cáo
---
Mình cần viết [báo cáo kết quả quý / đề xuất dự án / tài liệu hướng dẫn] gửi [người đọc]. Họ quan tâm nhất tới [điều gì] và có khoảng [5 phút] để đọc.
Thông tin mình có: [dán số liệu, ghi chú, hoặc đính kèm tệp].
Hãy đề xuất dàn ý: tên từng phần, ý chính của phần đó trong một câu, số liệu nào nên đưa vào.
Chỉ ra thông tin còn thiếu mà mình cần bổ sung. Chưa viết nội dung.
```

## Tóm tắt cho người bận

Người đọc bận rộn thường chỉ đọc đoạn đầu. Hãy viết đoạn đó sau cùng, khi cả bài đã xong.

```prompt
tieu-de: Tóm tắt điều hành
---
Dựa trên báo cáo ở trên, viết phần tóm tắt đặt ở đầu, tối đa [120 chữ], gồm đúng 4 ý theo thứ tự:
1. Kết luận quan trọng nhất.
2. Con số chứng minh.
3. Rủi ro hoặc điều kiện đi kèm.
4. Quyết định mình cần người đọc đưa ra.
Không dùng tính từ cảm tính. Mọi con số phải có trong báo cáo.
```

## Soát trước khi gửi

```prompt
tieu-de: Soát tài liệu theo bốn tiêu chí
---
Hãy soát tài liệu này như một biên tập viên, theo 4 tiêu chí:
- Đúng: con số, tên riêng, ngày tháng có mâu thuẫn nhau ở đâu không.
- Đủ: người đọc sẽ hỏi câu gì mà bài chưa trả lời.
- Gọn: đoạn nào bỏ đi cũng không mất ý.
- Hợp: chỗ nào dùng thuật ngữ mà [người đọc] có thể không hiểu.
Liệt kê theo từng tiêu chí, kèm vị trí. Chưa sửa gì, chờ mình chọn.
```

## Viết cùng nhau trong Claude Docs

**Claude Docs** là loại artifact dành cho tài liệu, có ở mọi gói.

- Tạo: nhờ Claude trong cuộc trò chuyện, gõ `/docs`, hoặc bấm **Output** rồi chọn **Docs**.
- Sửa: gõ thẳng vào tài liệu, hoặc bôi đen một đoạn, để lại bình luận và nhắc **@Claude** để nhờ sửa đúng đoạn đó.
- Chia sẻ: bấm **Share**, chọn quyền xem, bình luận hoặc sửa. Nhiều người sửa cùng lúc được.
- Xuất: Word, PDF, Markdown hoặc Google Docs.

Lưu ý: chỉ chủ tài liệu mới đổi tên hoặc xóa được. Xóa là xóa hẳn, không có thùng rác.

> [!tip] Báo cáo định kỳ
> Báo cáo tuần, báo cáo tháng theo cùng một khuôn là ứng viên tốt cho một skill kết hợp tác vụ theo lịch. Xem bài [[tu-dong-hoa-viec-lap]].

> [!todo]
> Lấy một báo cáo bạn đã viết tháng trước. Chạy prompt “soát theo bốn tiêu chí” và xem Claude tìm ra những gì bạn đã bỏ sót.

```trac-nghiem
? Vì sao nên chốt dàn ý trước khi viết?
* Sửa một dàn ý nhanh hơn nhiều so với sửa cả một bài viết sai hướng
- Vì Claude không viết được bài dài
- Vì dàn ý không tốn hạn mức
> Sai hướng ở dàn ý thì sửa mất một phút. Sai hướng ở bản hoàn chỉnh thì phải viết lại.
? Phần tóm tắt điều hành nên viết khi nào?
- Đầu tiên, trước mọi thứ
* Sau cùng, khi nội dung đã chốt
- Không cần viết
> Tóm tắt phải phản ánh đúng nội dung cuối cùng, nên viết sau khi bài đã xong.
```

## Nguồn tham khảo

- [Get started with Claude Docs](https://support.claude.com/en/articles/16923645-get-started-with-claude-docs)
- [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) (chuỗi nháp, soát, sửa)
