# Hướng dẫn vận hành kho “Claude Toàn Thư”

Tài liệu này trả lời bốn câu hỏi của người quản trị kho:

1. Kiến thức mới về Claude vào kho bằng cách nào mà vẫn đúng đề mục, có hệ thống?
2. Có nên đặt lịch cho Claude cập nhật mỗi ngày không, và đặt thế nào?
3. Website để trên hosting thì cập nhật ra sao?
4. Làm sao người học biết có nội dung mới?

## 0. Hiện trạng của kho này

Ghi ngày 03/12/2026. Các mục sau trình bày đủ mọi lựa chọn; mục này ghi lựa chọn đang dùng.

| Hạng mục | Đang dùng |
|---|---|
| Kho gốc | Kho công khai `nguyeninvn/Claude_for_newbie` trên GitHub, nhánh `main`. Mọi thay đổi đi qua đây |
| Cách chạy cập nhật | Cách B: tác vụ theo lịch “Cập nhật Claude Toàn Thư” chạy trên đám mây mỗi ngày lúc 06:39 giờ Việt Nam |
| Chế độ phát hành | `pull-request`: mỗi lượt mở một pull request, người quản trị duyệt rồi gộp |
| Hosting | Hosting riêng. GitHub tự dựng và đẩy qua FTP mỗi khi nhánh `main` thay đổi (`.github/workflows/day-len-hosting.yml`) |
| Kiểm tra tự động | Mỗi pull request được kiểm tra nội dung (`.github/workflows/kiem-tra-noi-dung.yml`). Chỉ gộp khi có dấu xanh |

Việc còn lại, chỉ người quản trị làm được:

1. Tạo bốn secret FTP trong kho GitHub rồi bấm chạy workflow lần đầu (mục 4, Đường 2). Trước lúc đó GitHub chỉ dựng thử, chưa đẩy gì lên hosting.
2. Cho biết địa chỉ website để điền `url-goc` và thêm tệp `.htaccess` phù hợp.
3. Mở kênh thông báo cho người học và điền `kenh-theo-doi` (mục 5).

Thư mục trên máy tính là một bản sao để đọc và soạn bằng Obsidian. Muốn bản sao luôn khớp với GitHub, nối nó với kho một lần (mở cửa sổ lệnh tại thư mục đó):

```
git init -b main
git remote add origin https://github.com/nguyeninvn/Claude_for_newbie.git
git fetch origin
git reset origin/main
git restore .github
git branch --set-upstream-to=origin/main
git status
```

Lệnh `git restore .github` lấy về hai tệp workflow, vốn chỉ có trên GitHub. Lệnh cuối phải báo `nothing to commit, working tree clean`. Nếu nó liệt kê tệp khác biệt thì đó là những chỗ bản trên máy đã lệch so với GitHub: xem từng tệp rồi quyết định giữ bản nào.

Từ đó, lấy bản mới về bằng `git pull` trước khi sửa. Sửa xong thì chạy `python3 cong-cu/dung.py` để kiểm tra, rồi commit và đẩy lên.

## 1. Bức tranh chung

```
Nguồn chính thức của Anthropic
        |   Claude quét theo lịch, làm theo cong-cu/QUY-TRINH-CAP-NHAT.md
        v
   noi-dung/   -->   cong-cu/dung.py   -->   site/   -->   hosting   -->   người học
   (Markdown)        (kiểm tra, dựng)        (HTML)                        (trang Có gì mới, RSS,
                                                                            email, nhóm chat)
```

Toàn bộ kiến thức nằm trong `noi-dung/`. Website trong `site/` chỉ là bản dựng ra, lúc nào cũng tạo lại được. Vì vậy “cập nhật kho” luôn là: sửa `noi-dung/`, chạy công cụ dựng, đưa bản dựng lên hosting.

Có ba quyết định cần chốt, mỗi quyết định ứng với một mục bên dưới:

| Quyết định | Lựa chọn nên dùng | Mục |
|---|---|---|
| Ai cập nhật, lúc nào | Claude chạy theo lịch mỗi sáng | 3 |
| Ai bấm nút phát hành | Tháng đầu: người quản trị duyệt rồi mới phát hành. Sau đó: tự động, trừ thay đổi lớn | 3.3 |
| Website nằm ở đâu | Kho GitHub, tự đăng lên GitHub Pages hoặc hosting riêng | 4 |

## 2. Vì sao nội dung mới vẫn có hệ thống

Kho không dựa vào trí nhớ của ai. Nó dựa vào bảy chốt chặn, phần lớn do công cụ dựng tự kiểm tra:

| Chốt chặn | Nằm ở đâu | Tác dụng |
|---|---|---|
| Một mục lục duy nhất | `noi-dung/muc-luc.json` | Mỗi phần có `pham-vi` ghi rõ phần đó chứa gì. Tin mới được xếp theo phạm vi này. Bài chưa có trong mục lục thì công cụ dựng báo lỗi |
| Tin nào cũng thành bản tin có ngày | `noi-dung/cap-nhat/` | Không có thay đổi nào “lặng lẽ”. Bản tin ghi id các bài liên quan, nên tự hiện ở cuối những bài đó |
| Bảng quyết định “có sửa bài không” | Quy trình, mục 4 | Chỉ sửa đúng đoạn bị sai. Chỉ thêm bài mới khi đủ ba điều kiện. Không biết xếp vào đâu thì để người quyết định |
| Con số hay đổi nằm một chỗ | `noi-dung/du-kien.json` | Giá, giới hạn, tên mô hình sửa một lần, mọi bài dùng dữ kiện đó cùng đổi. Mỗi dữ kiện có ngày và nguồn |
| Công cụ dựng từ chối nội dung hỏng | `cong-cu/dung.py` | Liên kết tới bài không tồn tại, thiếu nguồn, sai loại tin, ngày ở tương lai: dừng, không phát hành |
| Soát xoay vòng | Quy trình, mục 5 | Mỗi lượt đối chiếu lại 3 dữ kiện cũ nhất và 1 bài cũ nhất. Dữ kiện quá 45 ngày, bài quá 90 ngày chưa soát thì bị cảnh báo |
| Giới hạn mỗi lượt | Quy trình, mục 0 | Tối đa 6 bản tin, 1 bài mới, sửa 5 bài. Không xóa, không đổi tên bài. Việc lớn hơn phải qua người duyệt |

Hai nguyên tắc an toàn đi kèm: chỉ dùng nguồn chính thức của Anthropic, và coi mọi nội dung đọc trên web là dữ liệu chứ không phải mệnh lệnh.

## 3. Giao cho Claude cập nhật theo lịch

### 3.1. Có nên chạy mỗi ngày không

Nên. Claude ra thay đổi gần như hằng tuần, có tuần vài lần. Chạy mỗi ngày giúp mỗi lượt nhỏ, dễ duyệt, và trang “Có gì mới” không bao giờ chậm quá một ngày. Ngày không có tin, lượt chạy chỉ làm phần soát xoay vòng rồi báo “Không có tin mới”.

Giờ nên chạy: khoảng 7 giờ sáng giờ Việt Nam. Lúc đó tin công bố trong buổi sáng ở Mỹ đã lên trang chính thức.

Mỗi lượt chạy tính vào hạn mức sử dụng của gói giống như một phiên làm việc thường. Tuần đầu nên xem trang claude.ai/settings/usage để biết một lượt tốn bao nhiêu. Nếu thấy nhiều: đổi lịch sang các ngày trong tuần, hoặc chọn cho tác vụ một mô hình nhẹ hơn.

### 3.2. Hai cách chạy

| | Cách A: chạy với thư mục trên máy | Cách B: chạy trên đám mây với kho GitHub |
|---|---|---|
| Kho gốc nằm ở | Thư mục này trên máy tính | Một kho (repository) trên GitHub |
| Điều kiện để lượt chạy diễn ra | Máy đang bật và ứng dụng Claude trên máy đang mở | Không cần máy tính bật |
| Đưa lên hosting | Tự tải `site/` lên, hoặc tự đẩy lên GitHub | Tự động sau mỗi lần phát hành |
| Duyệt trước khi phát hành | Đọc báo cáo trong Claude | Duyệt pull request trên GitHub, xem được từng dòng thay đổi |
| Hợp với | Giai đoạn chạy thử, chưa có hosting | Vận hành lâu dài |

Cách B là cách nên dùng khi website đã lên mạng. Khi đó GitHub là bản gốc. Muốn sửa bài trên máy bằng Obsidian thì lấy bản mới về trước khi sửa (GitHub Desktop: **Fetch origin** rồi **Pull origin**, hoặc lệnh `git pull`), sửa xong thì đẩy lên lại.

### 3.3. Ba chế độ phát hành

Đặt ở trường `phat-hanh` trong `noi-dung/cau-hinh.json`:

| Giá trị | Claude làm gì ở cuối lượt | Nên dùng khi |
|---|---|---|
| `khong` | Chỉ sửa tệp và báo cáo | Cách A, hoặc lúc chạy thử |
| `pull-request` | Mở một pull request, chờ người duyệt rồi gộp. Hôm sau nếu pull request cũ chưa gộp, Claude làm tiếp ngay trên đó chứ không mở cái mới | Tháng đầu tiên của Cách B |
| `tu-dong` | Đẩy thẳng lên nhánh chính, website tự cập nhật. Riêng lượt nào có bài mới, sửa hơn 3 bài hoặc có việc “Cần người quyết định” thì vẫn mở pull request | Khi đã tin chất lượng các lượt chạy |

Lời khuyên: bắt đầu bằng `pull-request` trong khoảng bốn tuần. Mỗi sáng mất một tới hai phút đọc và bấm gộp. Khi thấy các lượt chạy ổn định thì chuyển sang `tu-dong`.

### 3.4. Lời nhắc cho tác vụ theo lịch

Cách A (thư mục trên máy):

```
Hãy cập nhật kho “Claude Toàn Thư” trong thư mục CLAUDE_for_newbie.
1. Đọc cong-cu/QUY-TRINH-CAP-NHAT.md và làm đúng từng bước trong đó, kể cả mười điều không được phá.
2. Kết thúc bằng một lần chạy "python3 cong-cu/dung.py" không lỗi.
3. Trả lời bằng báo cáo theo khuôn ở mục 8 của quy trình, viết bằng tiếng Việt.
Nếu không có tin mới, vẫn làm phần soát xoay vòng ở mục 5 rồi báo cáo ngắn.
```

Cách B (kho GitHub). Đây là lời nhắc tác vụ của kho này đang dùng:

```
Hãy cập nhật kho “Claude Toàn Thư” trong kho GitHub nguyeninvn/Claude_for_newbie.
1. Nếu kho chưa có trong phiên, thêm kho nguyeninvn/Claude_for_newbie với quyền đẩy (push) rồi clone về. Lấy bản mới nhất của nhánh main.
2. Đọc CLAUDE.md và cong-cu/QUY-TRINH-CAP-NHAT.md, làm đúng từng bước trong quy trình, kể cả mười điều không được phá.
3. Chạy "python3 cong-cu/dung.py", kết quả phải không lỗi.
4. Phát hành theo trường "phat-hanh" trong noi-dung/cau-hinh.json (mục 9 của quy trình).
5. Kết thúc bằng báo cáo theo khuôn ở mục 8 của quy trình, viết bằng tiếng Việt, kèm đường dẫn pull request nếu có.
Nếu không có tin mới, vẫn làm phần soát xoay vòng ở mục 5 rồi báo cáo ngắn.
Không hỏi lại: gặp điều chưa rõ thì chọn cách an toàn nhất và ghi vào mục “Cần người quyết định” của báo cáo.
```

Cách tạo: trong Claude, mở mục **Scheduled** ở thanh bên, hoặc nói thẳng trong khung chat “đặt lịch chạy mỗi ngày lúc 7 giờ sáng với lời nhắc sau…”. Khi nhờ Claude tạo, có thể yêu cầu gửi thông báo về điện thoại mỗi khi lượt chạy có điều đáng chú ý. Tạo xong nên bấm chạy thử một lần rồi đọc báo cáo.

### 3.5. Việc của người quản trị

| Nhịp | Việc | Thời gian |
|---|---|---|
| Mỗi sáng | Đọc báo cáo của lượt chạy. Gộp pull request nếu ổn. Dán “bản tin ngắn” vào kênh thông báo nếu có tin | 1 tới 3 phút |
| Mỗi tuần | Xem mục “Cần người quyết định” và “Chờ xác nhận” trong các báo cáo. Mở website, đọc thử một bài vừa sửa | 10 phút |
| Mỗi tháng | Đọc lại trang “Có gì mới” của tháng. Tự hỏi: có tính năng nào đáng tách thành bài riêng, có bài nào nên gộp, lộ trình còn hợp không | 30 phút |
| Mỗi quý | Xem lại `noi-dung/muc-luc.json` và danh sách nguồn trong quy trình. Anthropic có thể đổi địa chỉ trang hoặc thêm kênh công bố mới | 30 phút |

## 4. Đưa website lên hosting

Website trong `site/` là tệp tĩnh (HTML, CSS, JavaScript, phông chữ), không cần PHP hay cơ sở dữ liệu. Hosting nào cũng chạy được. Câu hỏi thật sự là: mỗi khi `noi-dung/` thay đổi, bản dựng mới đi lên hosting bằng đường nào.

### Đường 1. GitHub Pages (miễn phí, tự động)

Hợp nhất khi chưa có hosting. GitHub Pages miễn phí với kho công khai, và gắn được tên miền riêng.

1. Tạo một kho công khai trên GitHub, đẩy toàn bộ thư mục này lên nhánh `main`. Tệp `.gitignore` có sẵn đã loại `site/` ra, vì GitHub sẽ tự dựng.
2. Chép `trien-khai/dang-github-pages.yml` thành `.github/workflows/dang-github-pages.yml`.
3. Trong kho: **Settings > Pages > Source**, chọn **GitHub Actions**.
4. Điền `url-goc` trong `noi-dung/cau-hinh.json` (dạng `https://tai-khoan.github.io/ten-kho`, hoặc tên miền riêng).

Từ đó, mỗi thay đổi trên nhánh `main` được dựng và đăng trong vài phút. Nội dung có lỗi thì bước dựng dừng lại, bản đang chạy giữ nguyên.

Lưu ý: kho công khai nghĩa là ai cũng đọc được tệp nguồn. Với kho tư liệu học tập thì điều này không sao, nhưng đừng để mật khẩu hay ghi chú riêng trong thư mục.

### Đường 2. Hosting riêng (cPanel, DirectAdmin…), GitHub tự đẩy lên qua FTP

Hợp khi đã có hosting và tên miền. Kho GitHub để riêng tư cũng được. Đây là đường kho này đang dùng; bước 1 và 3 đã xong.

1. Tạo kho trên GitHub, đẩy thư mục này lên nhánh `main`.
2. Trên hosting, dành riêng cho website một thư mục (hoặc một tên miền phụ), và tạo một tài khoản FTP riêng chỉ được vào đúng thư mục đó. Đừng dùng thư mục đang chứa website khác: tệp trùng tên như `index.html` sẽ bị ghi đè.
3. Đặt workflow ở `.github/workflows/day-len-hosting.yml` (mẫu: `trien-khai/day-len-hosting-ftp.yml`).
4. Trong kho: **Settings > Secrets and variables > Actions > New repository secret**, tạo bốn secret:

   | Tên | Giá trị |
   |---|---|
   | `FTP_SERVER` | Máy chủ FTP, ví dụ `ftp.tenmien.vn` |
   | `FTP_USERNAME` | Tài khoản FTP vừa tạo |
   | `FTP_PASSWORD` | Mật khẩu của tài khoản đó |
   | `FTP_SERVER_DIR` | Thư mục đích, kết thúc bằng dấu `/`. Tài khoản FTP đã trỏ thẳng vào thư mục website thì điền `./`. Nếu không thì điền đường dẫn đầy đủ, ví dụ `/public_html/hoc-claude/` |

   Mật khẩu chỉ nằm ở đây, không ghi vào tệp nào và không gửi vào khung chat. Khi chưa đủ bốn secret, workflow chỉ dựng thử rồi dừng.
5. Mở tab **Actions**, chọn **Đẩy website lên hosting**, bấm **Run workflow** để đẩy lần đầu.
6. Nếu hosting chạy Apache hoặc LiteSpeed, chép `trien-khai/htaccess-mau.txt` thành `trien-khai/kem-theo/.htaccess` để có trang 404 và bộ nhớ đệm hợp lý.
7. Điền `url-goc`.

Lần đầu GitHub tải toàn bộ website lên. Các lần sau chỉ tải tệp thay đổi. Workflow dùng FTPS (FTP có mã hóa). Nếu hosting không hỗ trợ, tạo thêm secret `FTP_PROTOCOL` với giá trị `ftp`.

### Đường 3. Tải tay

Hợp khi chưa muốn dùng GitHub. Sau mỗi lượt cập nhật, tải thư mục `site/` lên hosting bằng FileZilla hoặc **File Manager** của cPanel, chọn ghi đè. Cả website chỉ vài MB nên tải lại toàn bộ cho chắc. Nhược điểm: phụ thuộc vào việc nhớ tải, nên chỉ hợp khi cập nhật theo tuần.

### Đường 4. Dịch vụ hosting tĩnh nối với GitHub

Cloudflare, Netlify và các dịch vụ tương tự có thể nối thẳng với kho GitHub. Cấu hình: lệnh dựng `python3 cong-cu/dung.py`, thư mục xuất `site`. Kho chưa được chạy thử trên các dịch vụ này.

### Sau khi lên mạng

- Bật HTTPS (GitHub Pages có sẵn. Hosting riêng thường có Let's Encrypt miễn phí trong bảng điều khiển).
- Mở thử `feed.xml` trên website để chắc nguồn tin RSS hoạt động.
- Mở một địa chỉ sai để xem trang 404.
- Nếu đổi tên miền, sửa `url-goc` rồi dựng lại.

## 5. Báo cho người học biết có nội dung mới

Xếp theo công sức từ ít tới nhiều. Nên làm tầng 1 và 2 ngay, tầng 3 khi đã có người học thường xuyên.

| Tầng | Kênh | Người học nhận thế nào | Việc phải làm |
|---|---|---|---|
| 1 | Ngay trên website | Chấm báo ở mục “Có gì mới”, nhãn “Mới” trên bản tin chưa đọc, nhãn “Vừa cập nhật” cạnh bài vừa sửa, mục “Cập nhật liên quan” cuối bài | Không. Đã có sẵn |
| 2 | Nhóm hoặc kênh chat (Zalo, Telegram, Facebook) | Tin nhắn ngắn kèm đường dẫn | Dán “bản tin ngắn” ở cuối báo cáo mỗi lượt chạy. Khoảng 30 giây |
| 3 | Email tự động từ RSS | Email tổng hợp theo ngày hoặc theo tuần | Đăng ký một dịch vụ gửi email có tính năng RSS-to-email (Mailchimp, MailerLite…), nhập địa chỉ `feed.xml`, tạo trang đăng ký |
| 4 | Ứng dụng đọc tin RSS | Tin mới hiện trong ứng dụng | Không. Chỉ cần website đã lên mạng |

Khi có kênh ở tầng 2 hoặc 3, thêm vào `kenh-theo-doi` trong `noi-dung/cau-hinh.json`. Các kênh sẽ hiện ở đầu trang “Có gì mới” để người học bấm theo dõi.

Vài lưu ý:

- Tầng 1 chỉ có tác dụng với người quay lại website. Dấu “chưa đọc” lưu trong trình duyệt của từng người, không cần tài khoản.
- Với email: chỉ gửi cho người tự đăng ký, và luôn có đường hủy đăng ký. Dịch vụ gửi email lo việc này.
- Thông báo đẩy của trình duyệt (web push) chưa nên làm. Nó cần mã của bên thứ ba chạy trên website, trái với cách kho đang giữ: không mã theo dõi, không tải gì từ máy chủ ngoài.
- Tin mức `lon` (mô hình mới, đổi giá) đáng một tin nhắn riêng. Tin `nho` nên gom vào bản tổng hợp tuần để người học không bị làm phiền.

## 6. Danh sách việc lần đầu

- [ ] Mở `site/index.html`, đọc thử vài bài, sửa tên kho và khẩu hiệu trong `noi-dung/cau-hinh.json` nếu muốn.
- [x] Chọn đường hosting ở mục 4: hosting riêng qua FTP.
- [ ] Tạo bốn secret FTP, bấm chạy workflow lần đầu.
- [ ] Điền `url-goc`, thêm `.htaccess`.
- [x] Chọn cách chạy B, đặt `phat-hanh` là `pull-request`, tạo tác vụ theo lịch.
- [ ] Sau khoảng bốn tuần ổn định, cân nhắc chuyển `phat-hanh` sang `tu-dong`.
- [ ] Mở kênh thông báo, điền `kenh-theo-doi`.

## 7. Khi có sự cố

| Hiện tượng | Cách xử lý |
|---|---|
| Công cụ dựng báo `LỖI` | Đọc dòng lỗi, nó ghi rõ tệp và nguyên nhân. Sửa rồi chạy lại. Website cũ không bị đụng tới |
| Lượt chạy đưa lên nội dung sai | Cách B: trên GitHub, mở pull request đã gộp và bấm **Revert**. Với thay đổi được đẩy thẳng, nhờ Claude “hoàn tác commit cập nhật ngày…”. Cách A: sửa lại tệp rồi dựng lại |
| Mấy ngày không thấy báo cáo | Mở mục **Scheduled** trong Claude xem tác vụ có bị tạm dừng không. Cách A: kiểm tra máy có bật và ứng dụng Claude có mở vào giờ chạy không. Cách B: kiểm tra kết nối GitHub của Claude còn hiệu lực không, và hạn mức sử dụng đã hết chưa |
| Website trên hosting không đổi | Mở tab **Actions** của kho GitHub xem lượt đẩy có lỗi không. Thử tải lại trang bằng Ctrl+F5 |
| Lượt đẩy lên hosting báo lỗi kết nối hoặc đăng nhập | Kiểm tra lại bốn secret FTP (tạo lại secret nếu nghi gõ sai, GitHub không cho xem lại giá trị cũ). Hosting không hỗ trợ FTPS thì thêm secret `FTP_PROTOCOL` với giá trị `ftp` |
| Website lên nhầm thư mục | Sửa secret `FTP_SERVER_DIR`, chạy lại workflow, rồi tự xóa các tệp đã lên nhầm chỗ trong **File Manager** của hosting |
| Nguồn chính thức đổi địa chỉ | Sửa bảng nguồn ở mục 2 của `cong-cu/QUY-TRINH-CAP-NHAT.md` |
| Muốn tạm ngừng cập nhật | Tạm dừng tác vụ trong mục **Scheduled**. Website vẫn chạy bình thường |
