---
tieu-de: Bảo Claude suy nghĩ kỹ hơn
tom-tat: Với bài toán khó, hãy cho Claude thời gian nghĩ. Bài này chỉ cách bật, cách dặn và cái giá phải trả.
thoi-luong: 6
kiem-chung: 2026-12-02
cap-nhat: 2026-12-02
tu-khoa: ["suy nghĩ", "thinking", "extended thinking", "effort", "lập luận", "từng bước", "bài toán khó"]
---

> [!success]
> - Phân biệt được hai núm chỉnh: Thinking và Effort.
> - Biết loại việc nào đáng để Claude nghĩ lâu.
> - Biết cách dặn Claude tự kiểm tra kết quả.

## Hai núm chỉnh

Trong bảng chọn mô hình có hai thứ dễ nhầm với nhau:

| Núm chỉnh | Tác dụng | Bạn thấy gì |
|---|---|---|
| **Thinking** (suy nghĩ) | Claude tự lập luận, thử vài hướng trước khi trả lời | Một mục “Thinking” có thể mở ra đọc |
| **Effort** (công sức) | Mức độ kỹ lưỡng của cả quá trình làm việc | Trả lời nhanh hay chậm, nông hay sâu |

Hai núm này độc lập nên bạn có thể kết hợp. Một số mô hình mới như Fable 5.2, Opus 5.5 và Sonnet 5.5 luôn bật suy nghĩ: muốn Claude nghĩ ít đi thì bạn hạ mức effort.

## Khi nào đáng để nghĩ lâu

```bac
tieu-de: Việc càng nhiều bước suy luận, càng nên tăng công sức
truc: Càng sang phải càng nên để Claude nghĩ lâu hơn
Dịch một câu, sửa chính tả | Mức thấp là đủ | Low
Viết email, tóm tắt | Mức mặc định | Default
Lập kế hoạch, so sánh phương án | Nên tăng effort | High
Toán, tài liệu phức tạp, bài toán nhiều bước | Tăng effort và bật suy nghĩ | Cao nhất
```

> [!warning]
> Nghĩ lâu hơn nghĩa là chờ lâu hơn và tốn hạn mức hơn. Đừng để mức cao nhất làm mặc định cho mọi việc.

## Dặn bằng lời cũng có tác dụng

Ngoài hai núm chỉnh, cách bạn viết prompt cũng định hướng cách Claude nghĩ. Tài liệu của Anthropic khuyên nên ==dặn chung như “hãy suy nghĩ thật kỹ”== thay vì ép Claude theo một trình tự cứng nhắc từng bước, vì mô hình thường tự tìm ra cách tiếp cận tốt hơn.

```prompt
tieu-de: Quyết định khó, cần cân nhắc nhiều mặt
khi-dung: Nên dùng với mô hình mạnh và effort cao.
---
Mình đang phân vân: [mô tả hai hoặc ba lựa chọn].
Hoàn cảnh của mình: [thu nhập, thời gian, ràng buộc, điều mình coi trọng].

Hãy suy nghĩ thật kỹ trước khi trả lời. Trong câu trả lời:
1. Nêu các giả định bạn đang dùng, để mình sửa nếu sai.
2. So sánh các lựa chọn theo những tiêu chí quan trọng nhất với hoàn cảnh của mình.
3. Chỉ ra điều gì có thể khiến kết luận đảo ngược.
4. Trước khi chốt, tự kiểm tra lại các con số và lập luận.
```

## Đọc phần suy nghĩ để làm gì

Mở mục “Thinking” ra, bạn sẽ thấy Claude hiểu đề bài thế nào. Đây là chỗ rất tốt để phát hiện sớm việc ==nó hiểu sai ý bạn==, từ đó sửa lời nhờ thay vì tranh cãi với kết quả.

> [!todo]
> Hỏi Claude một câu đố logic hoặc một bài toán chia tiền nhiều người. Thử ở effort thấp, rồi effort cao. So thời gian chờ và độ chính xác.

```trac-nghiem
? Thinking và Effort khác nhau thế nào?
- Là một, chỉ khác tên gọi
* Thinking là việc lập luận trước khi trả lời, Effort là mức kỹ lưỡng của cả quá trình
- Thinking dành cho gói trả phí, Effort dành cho gói Free
> Hai thiết lập này độc lập và có thể kết hợp với nhau.
? Cách dặn nào được khuyên dùng hơn với các mô hình hiện nay?
* “Hãy suy nghĩ thật kỹ, nêu giả định và tự kiểm tra lại”
- Liệt kê sẵn 15 bước Claude phải nghĩ theo đúng thứ tự
- Viết HOA cả prompt
> Lời dặn chung về mức độ kỹ lưỡng thường tốt hơn một quy trình cứng nhắc do bạn áp đặt.
```

## Nguồn tham khảo

- [Change the model, effort, and thinking settings](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings)
- [When should I use web search, extended thinking, and research?](https://support.claude.com/en/articles/11095361-when-should-i-use-web-search-extended-thinking-and-research)
- [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) (mục suy nghĩ và lập luận)
