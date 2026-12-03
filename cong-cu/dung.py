#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dựng kho tư liệu "Claude Toàn Thư": Markdown trong noi-dung/ -> website tĩnh trong site/.

Cách chạy (cần Python 3.8 trở lên, không cần cài thêm gì):
    python3 cong-cu/dung.py            dựng toàn bộ site
    python3 cong-cu/dung.py --kiem-tra chỉ kiểm tra nội dung, không ghi tệp

Công cụ dừng lại và báo LỖI nếu nội dung sai cấu trúc (liên kết hỏng, thiếu nguồn,
bài chưa xếp vào mục lục...). CẢNH BÁO thì vẫn dựng, nhưng nên xử lý sớm.
"""
import datetime
import hashlib
import html
import json
import re
import sys
import unicodedata
from email.utils import format_datetime
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
ND, GD = GOC / 'noi-dung', GOC / 'giao-dien'
RA = [GOC / 'site']  # đổi được bằng "thu-muc-xuat" trong cau-hinh.json
HOM_NAY = datetime.date.today()
LOI, CANH_BAO = [], []
CAU_HINH, MUC_LUC, DU_KIEN, TRANG_THAI = {}, {}, {}, {}
BAI, CAP_NHAT, PROMPT, THUAT_NGU = {}, [], [], []
THU_TU = []

TRANG_RIENG = {'index': 'index.html', 'lo-trinh': 'lo-trinh.html', 'cap-nhat': 'cap-nhat.html',
               'thu-vien-prompt': 'thu-vien-prompt.html', 'thuat-ngu': 'thuat-ngu.html',
               'gioi-thieu': 'gioi-thieu.html'}
TEN_TRANG = {'index': 'Trang chủ', 'lo-trinh': 'Lộ trình học', 'cap-nhat': 'Có gì mới',
             'thu-vien-prompt': 'Thư viện prompt', 'thuat-ngu': 'Từ điển thuật ngữ',
             'gioi-thieu': 'Giới thiệu và cách cập nhật'}
LOAI_CN = {'mo-hinh': 'Mô hình', 'tinh-nang': 'Tính năng', 'goi-gia': 'Gói và giá',
           'ung-dung': 'Ứng dụng', 'an-toan': 'An toàn và chính sách', 'kho': 'Về kho tư liệu'}
MUC_DO = {'lon': 'Thay đổi lớn', 'vua': 'Đáng chú ý', 'nho': 'Nhỏ'}
NHAN = {'tip': ('meo', 'Mẹo'), 'hint': ('meo', 'Mẹo'), 'warning': ('luu-y', 'Lưu ý'),
        'caution': ('luu-y', 'Lưu ý'), 'danger': ('canh-bao', 'Cảnh báo'),
        'example': ('vi-du', 'Ví dụ'), 'important': ('ghi-nho', 'Ghi nhớ'),
        'info': ('thong-tin', 'Nên biết'), 'note': ('ghi-chu', 'Ghi chú'),
        'todo': ('thuc-hanh', 'Thực hành'), 'question': ('tu-hoi', 'Thử nghĩ xem'),
        'success': ('ket-qua', 'Mục tiêu'), 'summary': ('tom-tat', 'Tóm tắt'),
        'abstract': ('tom-tat', 'Tóm tắt'), 'new': ('moi', 'Mới cập nhật'), 'quote': ('ghi-chu', 'Trích')}


# ---------------------------------------------------------------- tiện ích
def e(s):
    return html.escape(str(s), quote=True)


def doc(p):
    return Path(p).read_text(encoding='utf-8').replace('\r\n', '\n').lstrip('\ufeff')


def doc_json(p):
    try:
        return json.loads(doc(p))
    except Exception as ex:  # noqa
        LOI.append('{}: không đọc được JSON ({})'.format(Path(p).name, ex))
        return {}


def bo_dau(s):
    s = unicodedata.normalize('NFD', s.replace('đ', 'd').replace('Đ', 'D'))
    return ''.join(c for c in s if unicodedata.category(c) != 'Mn')


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', bo_dau(s).lower()).strip('-') or 'muc'


def la_ngay(s):
    try:
        datetime.date.fromisoformat(str(s))
        return True
    except Exception:  # noqa
        return False


def ngay_vn(s):
    d = datetime.date.fromisoformat(str(s))
    return '{:02d}/{:02d}/{}'.format(d.day, d.month, d.year)


def van_ban(h):
    t = re.sub(r'<(script|style|noscript)[^>]*>.*?</\1>', ' ', h, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return re.sub(r'\s+', ' ', html.unescape(t)).strip()


def tach(d, n):
    """Tách một dòng theo dấu | (không tách dấu | nằm trong [[...]])."""
    d = re.sub(r'\[\[[^\]]*\]\]', lambda m: m.group(0).replace('|', '\x01'), d)
    return [x.strip().replace('\x01', '|') for x in d.split('|', n - 1)]


def tach_dau(text, ten):
    meta = {}
    if not text.startswith('---'):
        return meta, text
    dong = text.split('\n')
    i = 1
    while i < len(dong) and dong[i].strip() != '---':
        d = dong[i]
        if d.strip() and not d.lstrip().startswith('#'):
            if ':' not in d:
                LOI.append('{}: dòng đầu tệp sai dạng "khóa: giá trị": {}'.format(ten, d))
            else:
                k, v = d.split(':', 1)
                v = v.strip()
                if v[:1] in ('[', '{', '"'):
                    try:
                        v = json.loads(v)
                    except Exception:  # noqa
                        LOI.append('{}: giá trị "{}" phải là JSON hợp lệ'.format(ten, k.strip()))
                meta[k.strip()] = v
        i += 1
    return meta, '\n'.join(dong[i + 1:])


class NguCanh:
    def __init__(self, ten, goc='', bai=None):
        self.ten, self.goc, self.bai = ten, goc, bai
        self.muc, self.ids = [], set()


# ---------------------------------------------------------------- nội dòng
RE_CODE = re.compile(r'`([^`\n]+)`')
RE_LINK = re.compile(r'\[([^\]\n]+)\]\(([^)\s]+)\)')
RE_WIKI = re.compile(r'\[\[([^\]|\n]+)(?:\|([^\]\n]+))?\]\]')
RE_BOLD = re.compile(r'\*\*(.+?)\*\*')
RE_ITAL = re.compile(r'(?<![\*\w])\*(?!\s)(.+?)(?<!\s)\*(?![\*\w])')
RE_MARK = re.compile(r'==(.+?)==')
RE_DK = re.compile(r'\{\{dk:([a-z0-9\.\-]+)\}\}')


def dinh_dang(t):
    t = RE_BOLD.sub(r'<strong>\1</strong>', t)
    t = RE_ITAL.sub(r'<em>\1</em>', t)
    return RE_MARK.sub(r'<mark>\1</mark>', t)


def lien_ket(url, chu, ctx):
    if re.match(r'^https?://', url):
        return '<a href="{}" target="_blank" rel="noopener noreferrer">{}</a>'.format(e(url), chu)
    if url.startswith('#'):
        return '<a href="{}">{}</a>'.format(e(url), chu)
    m = re.match(r'^(?:\.\./bai/|bai/|\./)?([a-z0-9\-]+)\.md(#[\w\-]+)?$', url)
    if m and m.group(1) in BAI:
        return '<a href="{}bai/{}.html{}">{}</a>'.format(ctx.goc, m.group(1), m.group(2) or '', chu)
    LOI.append('{}: liên kết không hợp lệ "{}"'.format(ctx.ten, url))
    return chu


def noi_dong(t, ctx):
    kho = []

    def giu(h):
        kho.append(h)
        return '\x00{}\x00'.format(len(kho) - 1)

    def thay_dk(m):
        gt = DU_KIEN.get('gia-tri', {}).get(m.group(1))
        if gt is None:
            LOI.append('{}: không có dữ kiện "{}" trong du-kien.json'.format(ctx.ten, m.group(1)))
            return '??'
        return str(gt.get('v', '??'))

    def thay_wiki(m):
        dich, chu, neo = m.group(1).strip(), m.group(2), ''
        if '#' in dich:
            dich, neo = dich.split('#', 1)
            neo = '#' + slug(neo)
        if dich in BAI:
            url, mac = '{}bai/{}.html{}'.format(ctx.goc, dich, neo), BAI[dich]['meta'].get('tieu-de', dich)
        elif dich in TRANG_RIENG:
            url, mac = ctx.goc + TRANG_RIENG[dich] + neo, TEN_TRANG[dich]
        else:
            LOI.append('{}: liên kết [[{}]] không tồn tại'.format(ctx.ten, dich))
            return giu(e(chu or dich))
        return giu('<a href="{}">{}</a>'.format(e(url), dinh_dang(e(chu or mac))))

    t = RE_DK.sub(thay_dk, t)
    t = RE_CODE.sub(lambda m: giu('<code>{}</code>'.format(e(m.group(1)))), t)
    t = RE_WIKI.sub(thay_wiki, t)
    t = RE_LINK.sub(lambda m: giu(lien_ket(m.group(2), dinh_dang(e(m.group(1))), ctx)), t)
    t = dinh_dang(e(t))
    for _ in range(4):
        if '\x00' not in t:
            break
        t = re.sub('\x00(\\d+)\x00', lambda m: kho[int(m.group(1))], t)
    return t


# ---------------------------------------------------------------- khối
RE_DS = re.compile(r'^(\s*)([-*+]|\d+[.)])\s+(.*)$')


def khoi(md, ctx):
    dong = md.split('\n')
    ra, i, n = [], 0, len(dong)
    while i < n:
        d = dong[i]
        s = d.strip()
        if not s:
            i += 1
            continue
        m = re.match(r'^```\s*([\w\-]*)\s*$', s)
        if m:
            j, buf = i + 1, []
            while j < n and not dong[j].strip().startswith('```'):
                buf.append(dong[j])
                j += 1
            if j >= n:
                LOI.append('{}: khối ```{} chưa đóng'.format(ctx.ten, m.group(1)))
            ra.append(thanh_phan(m.group(1), buf, ctx))
            i = j + 1
            continue
        m = re.match(r'^(#{1,4})\s+(.*)$', s)
        if m:
            cap, chu = max(2, len(m.group(1))), m.group(2).strip()
            hid, k = slug(chu), 2
            while hid in ctx.ids:
                hid = '{}-{}'.format(slug(chu), k)
                k += 1
            ctx.ids.add(hid)
            if cap == 2:
                ctx.muc.append((hid, chu))
            ra.append('<h{0} id="{1}">{2}</h{0}>'.format(cap, hid, noi_dong(chu, ctx)))
            i += 1
            continue
        if re.match(r'^(-{3,}|\*{3,})$', s):
            ra.append('<hr>')
            i += 1
            continue
        if s.startswith('>'):
            buf = []
            while i < n and dong[i].strip().startswith('>'):
                buf.append(re.sub(r'^\s*>\s?', '', dong[i]))
                i += 1
            ra.append(trich(buf, ctx))
            continue
        if s.startswith('|') and i + 1 < n and '-' in dong[i + 1] and re.match(r'^\s*\|[\s:\-|]+$', dong[i + 1]):
            buf = []
            while i < n and dong[i].strip().startswith('|'):
                buf.append(dong[i].strip())
                i += 1
            ra.append(bang(buf, ctx))
            continue
        if RE_DS.match(d):
            buf = []
            while i < n and dong[i].strip() and (RE_DS.match(dong[i]) or dong[i].startswith('  ')):
                buf.append(dong[i])
                i += 1
                if i + 1 < n and not dong[i].strip() and RE_DS.match(dong[i + 1]):
                    i += 1
            ra.append(danh_sach(buf, ctx))
            continue
        buf = [s]
        i += 1
        while i < n and dong[i].strip() and not re.match(r'^(```|#{1,4}\s|>|\|)', dong[i].strip()) \
                and not RE_DS.match(dong[i]):
            buf.append(dong[i].strip())
            i += 1
        ra.append('<p>{}</p>'.format(noi_dong(' '.join(buf), ctx)))
    return '\n'.join(ra)


def danh_sach(dong, ctx):
    muc = []
    for d in dong:
        m = RE_DS.match(d)
        if m:
            muc.append([len(m.group(1).expandtabs(4)), m.group(2)[0].isdigit(), m.group(3)])
        elif muc:
            muc[-1][2] += ' ' + d.strip()

    def dung(idx, thut):
        the = 'ol' if muc[idx][1] else 'ul'
        h = ['<{}>'.format(the)]
        while idx < len(muc) and muc[idx][0] >= thut:
            if muc[idx][0] > thut:
                con, idx = dung(idx, muc[idx][0])
                if h[-1].endswith('</li>'):
                    h[-1] = h[-1][:-5] + con + '</li>'
                else:
                    h.append('<li>{}</li>'.format(con))
                continue
            h.append('<li>{}</li>'.format(noi_dong(muc[idx][2], ctx)))
            idx += 1
        h.append('</{}>'.format(the))
        return ''.join(h), idx

    return dung(0, muc[0][0])[0]


def trich(buf, ctx):
    m = re.match(r'^\[!([\w\-]+)\]\s*(.*)$', buf[0].strip())
    if not m:
        return '<blockquote>{}</blockquote>'.format(khoi('\n'.join(buf), ctx))
    loai, nhan = NHAN.get(m.group(1).lower(), ('ghi-chu', 'Ghi chú'))
    td = m.group(2).strip()
    return '<aside class="ghi ghi-{}"><p class="ghi-nhan">{}</p>{}{}</aside>'.format(
        loai, e(nhan), '<p class="ghi-tieu-de">{}</p>'.format(noi_dong(td, ctx)) if td else '',
        khoi('\n'.join(buf[1:]), ctx))


def bang(buf, ctx):
    def o(d):
        return tach(d.strip().strip('|'), 99)
    h = ['<div class="bang-cuon"><table><thead><tr>']
    h += ['<th>{}</th>'.format(noi_dong(c, ctx)) for c in o(buf[0])]
    h.append('</tr></thead><tbody>')
    for d in buf[2:]:
        h.append('<tr>{}</tr>'.format(''.join('<td>{}</td>'.format(noi_dong(c, ctx)) for c in o(d))))
    h.append('</tbody></table></div>')
    return ''.join(h)


# ---------------------------------------------------------------- thành phần
def thuoc_tinh(buf, khoa):
    tt, con = {}, []
    for d in buf:
        m = re.match(r'^([a-z\-]+):\s*(.*)$', d.strip())
        if m and m.group(1) in khoa and m.group(1) not in tt:
            tt[m.group(1)] = m.group(2).strip()
        else:
            con.append(d)
    return tt, con


def chu_thich(tt, ctx, khoa='tieu-de'):
    return '<figcaption>{}</figcaption>'.format(noi_dong(tt[khoa], ctx)) if tt.get(khoa) else ''


def tp_luong(buf, ctx):
    tt, con = thuoc_tinh(buf, ('tieu-de', 'vong'))
    buoc = [tach(d, 2) for d in con if d.strip()]
    if len(buoc) < 2:
        LOI.append('{}: sơ đồ "luong" cần ít nhất 2 bước'.format(ctx.ten))
    h = ['<figure class="so-do luong{}{}" data-dong data-luong>'.format(
        ' ngang' if len(buoc) <= 3 else ' doc', ' co-vong' if tt.get('vong') else ''), chu_thich(tt, ctx),
        '<ol class="luong-buoc">']
    for p in buoc:
        h.append('<li class="buoc"><span class="buoc-ten">{}</span>{}</li>'.format(
            noi_dong(p[0], ctx), '<span class="buoc-ta">{}</span>'.format(noi_dong(p[1], ctx)) if len(p) > 1 and p[1] else ''))
    h.append('</ol>')
    if tt.get('vong'):
        h.append('<p class="luong-vong">{}</p>'.format(noi_dong(tt['vong'], ctx)))
    h.append('</figure>')
    return ''.join(h)


def tp_hoi_thoai(buf, ctx):
    tt, con = thuoc_tinh(buf, ('tieu-de',))
    tin = []
    for d in con:
        m = re.match(r'^\s*(ban|claude)\s*:\s?(.*)$', d, re.I)
        if m:
            tin.append([m.group(1).lower(), [m.group(2)]])
        elif tin:
            tin[-1][1].append(d)
    if not tin:
        LOI.append('{}: khối "hoi-thoai" chưa có dòng "ban:" hoặc "claude:"'.format(ctx.ten))
    h = ['<figure class="hoi-thoai" data-hoi-thoai><figcaption>{}<span class="nhan-vi-du">Ví dụ minh họa</span></figcaption>'
         '<div class="ht-than">'.format('<span>{}</span>'.format(noi_dong(tt['tieu-de'], ctx)) if tt.get('tieu-de') else '')]
    for ai, dong in tin:
        phan, vb = [], []
        for x in dong:
            mm = re.match(r'^\s*\[([^\[\]]+)\]\s*$', x)
            if mm:
                if vb:
                    phan.append(khoi('\n'.join(vb), ctx))
                    vb = []
                phan.append('<p class="tin-viec">{}</p>'.format(e(mm.group(1))))
            else:
                vb.append(x)
        if vb:
            phan.append(khoi('\n'.join(vb), ctx))
        h.append('<div class="tin tin-{}"><span class="tin-ai">{}</span><div class="tin-loi">{}</div></div>'.format(
            ai, 'Bạn' if ai == 'ban' else 'Claude', ''.join(phan)))
    h.append('</div><button type="button" class="nut nut-nho" data-xem-lai hidden>Xem lại từ đầu</button></figure>')
    return ''.join(h)


def tp_prompt(buf, ctx):
    tt, con = {}, buf
    sach = [d.strip() for d in buf]
    if '---' in sach:
        i = sach.index('---')
        tt, _ = thuoc_tinh(buf[:i], ('tieu-de', 'khi-dung'))
        con = buf[i + 1:]
    chu = '\n'.join(con).strip('\n')
    if not chu.strip():
        LOI.append('{}: khối "prompt" rỗng'.format(ctx.ten))
    than = re.sub(r'\[[^\[\]\n]{1,120}\]', lambda m: '<span class="cho-dien">{}</span>'.format(m.group(0)), e(chu))
    PROMPT.append({'tieu-de': tt.get('tieu-de', ''), 'khi-dung': tt.get('khi-dung', ''), 'chu': chu, 'bai': ctx.bai})
    return ('<figure class="bang-den" data-prompt><figcaption><span class="bd-ten">{}</span>'
            '<button type="button" class="nut-chep" data-chep>Chép prompt</button></figcaption>'
            '<pre class="bd-chu">{}</pre>{}</figure>').format(
        noi_dong(tt.get('tieu-de') or 'Prompt mẫu', ctx), than,
        '<p class="bd-khi">{}</p>'.format(noi_dong(tt['khi-dung'], ctx)) if tt.get('khi-dung') else '')


def tp_so_sanh(buf, ctx):
    muc, k = {}, None
    for d in buf:
        m = re.match(r'^(chua-tot|tot|vi-sao):\s?(.*)$', d.strip())
        if m:
            k = m.group(1)
            muc[k] = [m.group(2)]
        elif k:
            muc[k].append(d)
    if 'chua-tot' not in muc or 'tot' not in muc:
        LOI.append('{}: khối "so-sanh" cần cả "chua-tot:" và "tot:"'.format(ctx.ten))
        return ''
    return ('<div class="so-sanh"><div class="ss ss-chua"><p class="ss-nhan">Chưa tốt</p>{}</div>'
            '<div class="ss ss-tot"><p class="ss-nhan">Tốt hơn</p>{}</div>{}</div>').format(
        khoi('\n'.join(muc['chua-tot']), ctx), khoi('\n'.join(muc['tot']), ctx),
        '<div class="ss-vi-sao"><p class="ss-nhan">Vì sao</p>{}</div>'.format(khoi('\n'.join(muc['vi-sao']), ctx)) if 'vi-sao' in muc else '')


def tp_trac_nghiem(buf, ctx):
    cau = []
    for d in buf:
        s = d.strip()
        if not s:
            continue
        if s.startswith('?'):
            cau.append({'hoi': s[1:].strip(), 'lua': [], 'giai': ''})
        elif not cau:
            LOI.append('{}: trắc nghiệm phải bắt đầu bằng dòng "? câu hỏi"'.format(ctx.ten))
            return ''
        elif s[:2] in ('- ', '* '):
            cau[-1]['lua'].append((s[2:].strip(), s[0] == '*'))
        elif s.startswith('>'):
            cau[-1]['giai'] = (cau[-1]['giai'] + ' ' + s[1:].strip()).strip()
        else:
            cau[-1]['hoi'] += ' ' + s
    h = ['<section class="trac-nghiem" data-trac-nghiem><h2 id="tu-kiem-tra">Tự kiểm tra</h2>']
    ctx.muc.append(('tu-kiem-tra', 'Tự kiểm tra'))
    for i, c in enumerate(cau, 1):
        if len(c['lua']) < 2 or sum(1 for x in c['lua'] if x[1]) != 1:
            LOI.append('{}: câu trắc nghiệm {} cần ít nhất 2 lựa chọn và đúng 1 đáp án đánh dấu *'.format(ctx.ten, i))
        h.append('<div class="cau" data-cau><p class="cau-hoi"><span class="cau-so">Câu {}.</span> {}</p><div class="cau-lua">'.format(i, noi_dong(c['hoi'], ctx)))
        for chu, dung in c['lua']:
            h.append('<button type="button" class="lua" data-d="{}">{}</button>'.format(1 if dung else 0, noi_dong(chu, ctx)))
        h.append('</div><p class="cau-giai" hidden>{}</p></div>'.format(noi_dong(c['giai'], ctx)))
    h.append('<p class="tn-ket" data-tn-ket hidden></p></section>')
    return ''.join(h)


def doc_manh(ten, ctx):
    for duoi in ('.html', '.svg'):
        p = GD / 'hinh' / (ten + duoi)
        if p.exists():
            noi = doc(p).replace('{{goc}}', ctx.goc)
            if re.search(r'<script|<style|\sstyle=|\son[a-z]+=', noi, re.I):
                LOI.append('giao-dien/hinh/{}: không được chứa script, style nội tuyến hay on...='.format(p.name))
            return noi
    LOI.append('{}: không tìm thấy hình "{}" trong giao-dien/hinh/'.format(ctx.ten, ten))
    return ''


def tp_hinh(buf, ctx):
    tt, _ = thuoc_tinh(buf, ('ten', 'chu-thich'))
    return '<figure class="so-do hinh hinh-{}" data-dong>{}{}</figure>'.format(
        e(tt.get('ten', '')), doc_manh(tt.get('ten', ''), ctx), chu_thich(tt, ctx, 'chu-thich'))


def tp_cong_cu(buf, ctx):
    tt, _ = thuoc_tinh(buf, ('ten',))
    return doc_manh('cong-cu-' + tt.get('ten', ''), ctx)


def tp_trung_tam(buf, ctx):
    tt, con = thuoc_tinh(buf, ('tieu-de', 'tam'))
    nhanh = [tach(d, 2) for d in con if d.strip()]
    nua = (len(nhanh) + 1) // 2

    def cot(ds, lop):
        return '<ul class="tt-nhanh {}">{}</ul>'.format(lop, ''.join(
            '<li><strong>{}</strong>{}</li>'.format(noi_dong(a[0], ctx), '<span>{}</span>'.format(noi_dong(a[1], ctx)) if len(a) > 1 else '')
            for a in ds))
    return '<figure class="so-do trung-tam" data-dong>{}<div class="tt-luoi">{}<div class="tt-tam"><span>{}</span></div>{}</div></figure>'.format(
        chu_thich(tt, ctx), cot(nhanh[:nua], 'tt-trai'), noi_dong(tt.get('tam', 'Claude'), ctx), cot(nhanh[nua:], 'tt-phai'))


def tp_bac(buf, ctx):
    tt, con = thuoc_tinh(buf, ('tieu-de', 'truc'))
    muc = [tach(d, 3) for d in con if d.strip()]
    h = ['<figure class="so-do bac bac-{}" data-dong>'.format(len(muc)), chu_thich(tt, ctx), '<ol class="bac-cot">']
    for a in muc:
        h.append('<li class="bac-muc">{}<strong>{}</strong>{}</li>'.format(
            '<span class="bac-phu">{}</span>'.format(noi_dong(a[2], ctx)) if len(a) > 2 and a[2] else '',
            noi_dong(a[0], ctx), '<span class="bac-ta">{}</span>'.format(noi_dong(a[1], ctx)) if len(a) > 1 else ''))
    h.append('</ol>{}</figure>'.format('<p class="bac-truc">{}</p>'.format(noi_dong(tt['truc'], ctx)) if tt.get('truc') else ''))
    return ''.join(h)


def lop_muc(so):
    return 'm{}'.format(int(round(max(0, min(100, float(so))) / 5.0) * 5))


def tp_do(buf, ctx):
    tt, con = thuoc_tinh(buf, ('tieu-de', 'ghi-chu'))
    h = ['<figure class="so-do do" data-dong>', chu_thich(tt, ctx), '<ul class="do-ds">']
    for d in con:
        if not d.strip():
            continue
        a = tach(d, 3)
        try:
            lop = lop_muc(a[1])
        except Exception:  # noqa
            LOI.append('{}: khối "do" cần dạng "Nhãn | số 0-100 | chú thích"'.format(ctx.ten))
            continue
        h.append('<li><span class="do-nhan">{}</span><span class="do-thanh"><span class="do-muc {}"></span></span>{}</li>'.format(
            noi_dong(a[0], ctx), lop, '<span class="do-chu">{}</span>'.format(noi_dong(a[2], ctx)) if len(a) > 2 else ''))
    h.append('</ul>{}</figure>'.format('<p class="so-do-ghi">{}</p>'.format(noi_dong(tt['ghi-chu'], ctx)) if tt.get('ghi-chu') else ''))
    return ''.join(h)


def tp_token(buf, ctx):
    tt, _ = thuoc_tinh(buf, ('cau', 'chu-thich'))
    manh = re.findall(r'[^\s\.,;:!?…]+|[\.,;:!?…]', tt.get('cau', ''))
    chip = ''.join('<span class="tk tk{}">{}</span>'.format(i % 4, e(x)) for i, x in enumerate(manh))
    return '<figure class="so-do the-token" data-dong><p class="tk-dong">{}</p><p class="so-do-ghi">{} mảnh. {}</p></figure>'.format(
        chip, len(manh), noi_dong(tt.get('chu-thich', 'Cách cắt ở đây chỉ để minh họa.'), ctx))


def tp_du_doan(buf, ctx):
    tt, con = thuoc_tinh(buf, ('cau', 'chu-thich'))
    h = ['<figure class="so-do du-doan" data-dong><p class="dd-cau">{} <span class="dd-cho"></span></p><ol class="dd-ung">'.format(e(tt.get('cau', '')))]
    for d in con:
        if d.strip():
            a = tach(d, 2)
            h.append('<li><span class="dd-tu">{}</span><span class="do-thanh"><span class="do-muc {}"></span></span><span class="dd-so">{}%</span></li>'.format(
                e(a[0]), lop_muc(a[1]), e(a[1])))
    h.append('</ol>{}</figure>'.format(chu_thich(tt, ctx, 'chu-thich')))
    return ''.join(h)


def tp_dong_tg(buf, ctx):
    tt, con = thuoc_tinh(buf, ('tieu-de',))
    h = ['<figure class="so-do dong-tg" data-dong>', chu_thich(tt, ctx), '<ol class="tg-ds">']
    for d in con:
        if d.strip():
            a = tach(d, 3)
            h.append('<li><span class="tg-moc">{}</span><div class="tg-noi"><strong>{}</strong>{}</div></li>'.format(
                noi_dong(a[0], ctx), noi_dong(a[1] if len(a) > 1 else '', ctx),
                '<p>{}</p>'.format(noi_dong(a[2], ctx)) if len(a) > 2 else ''))
    h.append('</ol></figure>')
    return ''.join(h)


def tp_bang_dk(buf, ctx):
    tt, _ = thuoc_tinh(buf, ('ten',))
    b = DU_KIEN.get('bang', {}).get(tt.get('ten', ''))
    if not b:
        LOI.append('{}: không có bảng dữ kiện "{}" trong du-kien.json'.format(ctx.ten, tt.get('ten')))
        return ''
    h = ['<figure class="bang-dk"><figcaption>{}</figcaption><div class="bang-cuon"><table><thead><tr>'.format(noi_dong(b.get('tieu-de', ''), ctx))]
    h += ['<th>{}</th>'.format(noi_dong(c, ctx)) for c in b['cot']]
    h.append('</tr></thead><tbody>')
    for r in b['hang']:
        h.append('<tr>{}</tr>'.format(''.join('<td>{}</td>'.format(noi_dong(str(c), ctx)) for c in r)))
    nguon = ', '.join('<a href="{}" target="_blank" rel="noopener noreferrer">{}</a>'.format(e(x['url']), e(x['ten'])) for x in b.get('nguon', []))
    h.append('</tbody></table></div><p class="bang-dk-chan">{}Kiểm chứng ngày {}. Nguồn: {}.</p></figure>'.format(
        noi_dong(b['ghi-chu'], ctx) + ' ' if b.get('ghi-chu') else '', ngay_vn(b['ngay']), nguon))
    return ''.join(h)


def tp_cay(buf, ctx):
    try:
        d = json.loads('\n'.join(buf))
        nut = d['nut']
        assert d['bat-dau'] in nut
        for k, v in nut.items():
            if 'ket' in v:
                continue
            assert v['hoi'] and v['chon']
            for c in v['chon']:
                assert c[1] in nut, 'nút "{}" trỏ tới "{}" không tồn tại'.format(k, c[1])
    except Exception as ex:  # noqa
        LOI.append('{}: khối "cay" sai cấu trúc ({})'.format(ctx.ten, ex))
        return ''
    ket = ''.join('<li>{}</li>'.format(noi_dong(v['ket'], ctx)) for v in nut.values() if 'ket' in v)
    for v in nut.values():
        if 'ket' in v:
            v['ket'] = noi_dong(v['ket'], ctx)
    return ('<div class="cay" data-cay="{}"><p class="cay-ten">{}</p><div class="cay-than">'
            '<p>Các gợi ý có thể gặp:</p><ul>{}</ul></div></div>').format(
        e(json.dumps(d, ensure_ascii=False)), e(d.get('tieu-de', 'Chọn nhanh')), ket)


THANH_PHAN = {'luong': tp_luong, 'hoi-thoai': tp_hoi_thoai, 'prompt': tp_prompt, 'so-sanh': tp_so_sanh,
              'trac-nghiem': tp_trac_nghiem, 'hinh': tp_hinh, 'cong-cu': tp_cong_cu, 'trung-tam': tp_trung_tam,
              'bac': tp_bac, 'do': tp_do, 'the-token': tp_token, 'du-doan': tp_du_doan,
              'dong-thoi-gian': tp_dong_tg, 'bang-du-kien': tp_bang_dk, 'cay': tp_cay}


def thanh_phan(ten, buf, ctx):
    f = THANH_PHAN.get(ten)
    if f:
        return f(buf, ctx)
    return '<pre class="ma"><code>{}</code></pre>'.format(e('\n'.join(buf)))


# ---------------------------------------------------------------- nạp nội dung
def nap():
    CAU_HINH.update(doc_json(ND / 'cau-hinh.json'))
    xuat_ra = str(CAU_HINH.get('thu-muc-xuat', 'site')).strip('/\\ ')
    if not re.match(r'^[A-Za-z0-9_\-]+$', xuat_ra) or xuat_ra in ('noi-dung', 'giao-dien', 'cong-cu', 'trien-khai'):
        LOI.append('cau-hinh.json: "thu-muc-xuat" phải là tên một thư mục riêng, ví dụ "site" hoặc "docs"')
    else:
        RA[0] = GOC / xuat_ra
    MUC_LUC.update(doc_json(ND / 'muc-luc.json'))
    DU_KIEN.update(doc_json(ND / 'du-kien.json'))
    if (ND / 'cap-nhat' / '_trang-thai.json').exists():
        TRANG_THAI.update(doc_json(ND / 'cap-nhat' / '_trang-thai.json'))
    for p in sorted((ND / 'bai').glob('*.md')):
        meta, than = tach_dau(doc(p), 'bai/' + p.name)
        if not re.match(r'^[a-z0-9\-]+$', p.stem):
            LOI.append('bai/{}: tên tệp chỉ gồm chữ thường không dấu, số và dấu gạch nối'.format(p.name))
        for k in ('tieu-de', 'tom-tat', 'thoi-luong', 'kiem-chung'):
            if not meta.get(k):
                LOI.append('bai/{}: thiếu "{}" ở đầu tệp'.format(p.name, k))
        if meta.get('kiem-chung') and not la_ngay(meta['kiem-chung']):
            LOI.append('bai/{}: "kiem-chung" phải có dạng NĂM-THÁNG-NGÀY'.format(p.name))
        BAI[p.stem] = {'id': p.stem, 'meta': meta, 'than': than}
    for i, ph in enumerate(MUC_LUC.get('phan', []), 1):
        ph['so'] = i
        for j, b in enumerate(ph.get('bai', []), 1):
            if b not in BAI:
                LOI.append('muc-luc.json: bài "{}" (phần {}) chưa có tệp trong noi-dung/bai/'.format(b, i))
            elif 'phan' in BAI[b]:
                LOI.append('muc-luc.json: bài "{}" bị xếp vào hai chỗ'.format(b))
            else:
                BAI[b].update(phan=ph, so='{}.{}'.format(i, j))
                THU_TU.append(b)
    for b in BAI:
        if 'phan' not in BAI[b]:
            LOI.append('bai/{}.md: chưa được xếp vào phần nào trong muc-luc.json'.format(b))
    for lt in MUC_LUC.get('lo-trinh-goi-y', []):
        for b in lt.get('bai', []):
            if b not in BAI:
                LOI.append('muc-luc.json: lộ trình "{}" nhắc tới bài "{}" không tồn tại'.format(lt.get('ten'), b))
    for p in sorted((ND / 'cap-nhat').glob('*.md')):
        if p.name.startswith('_'):
            continue
        meta, than = tach_dau(doc(p), 'cap-nhat/' + p.name)
        ten = 'cap-nhat/' + p.name
        if not la_ngay(meta.get('ngay', '')):
            LOI.append('{}: thiếu hoặc sai "ngay" (NĂM-THÁNG-NGÀY)'.format(ten))
            continue
        if not meta.get('tieu-de'):
            LOI.append('{}: thiếu "tieu-de"'.format(ten))
        if meta.get('loai') not in LOAI_CN:
            LOI.append('{}: "loai" phải là một trong: {}'.format(ten, ', '.join(LOAI_CN)))
        if meta.get('muc-do', 'vua') not in MUC_DO:
            LOI.append('{}: "muc-do" phải là lon, vua hoặc nho'.format(ten))
        if not isinstance(meta.get('bai', []), list):
            LOI.append('{}: "bai" phải là danh sách, ví dụ ["tri-nho"]'.format(ten))
            meta['bai'] = []
        for b in meta.get('bai', []):
            if b not in BAI:
                LOI.append('{}: bài liên quan "{}" không tồn tại'.format(ten, b))
        if meta.get('loai') != 'kho' and not re.search(r'\]\(https?://', than):
            LOI.append('{}: bản tin phải có ít nhất một liên kết nguồn chính thức'.format(ten))
        if datetime.date.fromisoformat(meta['ngay']) > HOM_NAY + datetime.timedelta(days=1):
            LOI.append('{}: ngày {} nằm ở tương lai'.format(ten, meta['ngay']))
        CAP_NHAT.append({'id': p.stem, 'meta': meta, 'than': than})
    CAP_NHAT.sort(key=lambda u: (u['meta']['ngay'], u['id']), reverse=True)
    han = int(CAU_HINH.get('han-du-kien-ngay', 45))
    for k, v in sorted(DU_KIEN.get('gia-tri', {}).items()):
        if not la_ngay(v.get('ngay', '')) or not v.get('nguon'):
            LOI.append('du-kien.json: dữ kiện "{}" thiếu "ngay" hoặc "nguon"'.format(k))
        elif (HOM_NAY - datetime.date.fromisoformat(v['ngay'])).days > han:
            CANH_BAO.append('Dữ kiện "{}" kiểm chứng từ {} (quá {} ngày), cần soát lại với nguồn'.format(k, ngay_vn(v['ngay']), han))
    for k, v in sorted(DU_KIEN.get('bang', {}).items()):
        if not la_ngay(v.get('ngay', '')) or not v.get('nguon'):
            LOI.append('du-kien.json: bảng "{}" thiếu "ngay" hoặc "nguon"'.format(k))
        elif (HOM_NAY - datetime.date.fromisoformat(v['ngay'])).days > han:
            CANH_BAO.append('Bảng dữ kiện "{}" kiểm chứng từ {} (quá {} ngày), cần soát lại'.format(k, ngay_vn(v['ngay']), han))
    han_bai = int(CAU_HINH.get('han-bai-ngay', 90))
    for b in THU_TU:
        kc = BAI[b]['meta'].get('kiem-chung')
        if la_ngay(kc) and (HOM_NAY - datetime.date.fromisoformat(kc)).days > han_bai:
            CANH_BAO.append('Bài "{}" kiểm chứng từ {} (quá {} ngày), cần đọc lại với nguồn'.format(b, ngay_vn(kc), han_bai))


def dung_bai():
    for i, b in enumerate(THU_TU):
        bai = BAI[b]
        ctx = NguCanh('bai/{}.md'.format(b), '../', b)
        bai['html'] = khoi(bai['than'], ctx)
        bai['muc'] = ctx.muc
        bai['truoc'] = THU_TU[i - 1] if i else None
        bai['sau'] = THU_TU[i + 1] if i + 1 < len(THU_TU) else None
        if not re.search(r'href="https?://', bai['html']):
            CANH_BAO.append('Bài "{}" chưa dẫn nguồn chính thức nào'.format(b))
        if 'data-trac-nghiem' not in bai['html']:
            CANH_BAO.append('Bài "{}" chưa có phần tự kiểm tra'.format(b))


# ---------------------------------------------------------------- khung trang
def muc_luc_html(goc, hien=None):
    h = ['<p class="ml-dau"><a href="{}index.html">{}</a></p><ul class="ml-trang">'.format(goc, e(CAU_HINH.get('ten', '')))]
    for k in ('lo-trinh', 'thu-vien-prompt', 'thuat-ngu', 'cap-nhat', 'gioi-thieu'):
        h.append('<li><a href="{}{}"{}>{}</a></li>'.format(goc, TRANG_RIENG[k], ' data-cn-link' if k == 'cap-nhat' else '', e(TEN_TRANG[k])))
    h.append('</ul>')
    for ph in MUC_LUC.get('phan', []):
        mo = hien and BAI[hien]['phan'] is ph
        h.append('<details class="ml-phan"{}><summary><span class="ml-so">Phần {}</span> {}</summary><ol>'.format(
            ' open' if mo else '', ph['so'], e(ph['ten'])))
        for b in ph.get('bai', []):
            if b in BAI:
                h.append('<li><a href="{}bai/{}.html" data-bai="{}"{}>{}</a></li>'.format(
                    goc, b, b, ' aria-current="page"' if b == hien else '', e(BAI[b]['meta'].get('tieu-de', b))))
        h.append('</ol></details>')
    return ''.join(h)


def trang(duong, loai, tieu_de, mo_ta, noi_dung, hien=None, lop='', goc=None):
    if goc is None:
        goc = '../' * duong.count('/')
    ten = CAU_HINH.get('ten', 'Claude Toàn Thư')
    url_goc = CAU_HINH.get('url-goc', '').rstrip('/')
    the = []
    if url_goc:
        the.append('<link rel="canonical" href="{}/{}">'.format(e(url_goc), e(duong)))
        the.append('<meta property="og:url" content="{}/{}">'.format(e(url_goc), e(duong)))
    the.append('<meta property="og:title" content="{}">'.format(e(tieu_de)))
    the.append('<meta property="og:description" content="{}">'.format(e(mo_ta)))
    the.append('<meta property="og:type" content="{}">'.format('article' if loai == 'bai' else 'website'))
    thay = {
        'goc': goc, 'loai': loai, 'lop-than': lop, 'ten-kho': e(ten),
        'tieu-de-trang': e(tieu_de if loai == 'chu' else '{} | {}'.format(tieu_de, ten)),
        'mo-ta': e(mo_ta), 'the-dau': '\n'.join(the), 'phien-ban': PHIEN_BAN[0],
        'muc-luc': muc_luc_html(goc, hien), 'noi-dung': noi_dung,
        'so-ngay-moi': str(int(CAU_HINH.get('so-ngay-moi', 14))),
    }
    ra = KHUON[0]
    for k, v in thay.items():
        ra = ra.replace('{{' + k + '}}', v)
    ghi(duong, ra)


KHUON, PHIEN_BAN, DA_GHI = [''], ['0'], {}


def ghi(duong, noi, nhi_phan=False):
    DA_GHI[duong] = noi if nhi_phan else noi.encode('utf-8')


def the_thong_tin(bai):
    m = bai['meta']
    return ('<ul class="the-tt"><li class="the the-cap">{}</li><li class="the">{} phút đọc</li>'
            '<li class="the">Kiểm chứng {}</li></ul>').format(
        e(m.get('cap-do') or bai['phan'].get('cap-do', '')), e(m.get('thoi-luong', '')), ngay_vn(m['kiem-chung']))


def trang_bai(b):
    bai = BAI[b]
    m, ph = bai['meta'], bai['phan']
    h = ['<article class="bai" data-bai="{}">'.format(b),
         '<header class="bai-dau"><p class="duong-dan"><a href="../lo-trinh.html#phan-{}">Phần {}: {}</a>'
         '<span class="bai-so">Bài {}</span></p>'.format(ph['so'], ph['so'], e(ph['ten']), bai['so']),
         '<h1>{}</h1><p class="tom-tat">{}</p>{}</header>'.format(e(m['tieu-de']), e(m['tom-tat']), the_thong_tin(bai))]
    if len(bai['muc']) >= 3:
        h.append('<nav class="trong-bai" aria-label="Trong bài này"><p>Trong bài này</p><ol>{}</ol></nav>'.format(
            ''.join('<li><a href="#{}">{}</a></li>'.format(i, e(re.sub(r'[*`=]', '', t))) for i, t in bai['muc'])))
    h.append('<div class="bai-than">{}</div>'.format(bai['html']))
    lq = [u for u in CAP_NHAT if b in u['meta'].get('bai', [])][:6]
    if lq:
        h.append('<section class="bai-cn"><h2 id="cap-nhat-lien-quan">Cập nhật liên quan tới bài này</h2><ul>{}</ul></section>'.format(
            ''.join('<li><span class="cn-ngay">{}</span> <a href="../cap-nhat.html#{}">{}</a></li>'.format(
                ngay_vn(u['meta']['ngay']), u['id'], e(u['meta']['tieu-de'])) for u in lq)))
    h.append('<footer class="bai-chan"><button type="button" class="nut nut-chinh" data-da-hoc="{}">Đánh dấu đã học xong</button>'.format(b))
    h.append('<nav class="truoc-sau" aria-label="Bài trước và bài sau">')
    if bai['truoc']:
        h.append('<a class="ts ts-truoc" href="{}.html"><span>Bài trước</span>{}</a>'.format(bai['truoc'], e(BAI[bai['truoc']]['meta']['tieu-de'])))
    if bai['sau']:
        h.append('<a class="ts ts-sau" href="{}.html"><span>Bài tiếp theo</span>{}</a>'.format(bai['sau'], e(BAI[bai['sau']]['meta']['tieu-de'])))
    h.append('</nav></footer></article>')
    trang('bai/{}.html'.format(b), 'bai', m['tieu-de'], m['tom-tat'], ''.join(h), hien=b, lop='co-ml')


def hinh_lo_trinh(goc):
    """Vẽ lộ trình bằng SVG: một nét mực đi qua các phần."""
    phan = MUC_LUC.get('phan', [])
    cot, xs, y0, dy = 3, [96, 280, 464], 84, 122
    diem = []
    for i in range(len(phan)):
        hang, vt = divmod(i, cot)
        diem.append((xs[vt] if hang % 2 == 0 else xs[cot - 1 - vt], y0 + hang * dy))
    cao = y0 + ((len(phan) - 1) // cot) * dy + 86
    d = ['M{},{}'.format(*diem[0])] if diem else []
    for i in range(1, len(diem)):
        (x1, y1), (x2, y2) = diem[i - 1], diem[i]
        if y1 == y2:
            d.append('L{},{}'.format(x2, y2))
        else:
            lech = 78 if x1 > 280 else -78
            d.append('C{},{} {},{} {},{}'.format(x1 + lech, y1, x2 + lech, y2, x2, y2))
    h = ['<svg class="lo-trinh-ve" viewBox="0 0 560 {}" role="img" aria-label="Lộ trình học qua {} phần">'.format(cao, len(phan)),
         '<path class="lt-nen" d="{}" fill="none"/>'.format(' '.join(d)),
         '<path class="lt-duong" d="{}" fill="none" pathLength="1"/>'.format(' '.join(d))]
    for i, ph in enumerate(phan):
        x, y = diem[i]
        h.append('<a class="lt-tram" href="{}lo-trinh.html#phan-{}" data-phan="{}"><circle cx="{}" cy="{}" r="19"/>'
                 '<text class="lt-so" x="{}" y="{}" text-anchor="middle">{}</text>'
                 '<text class="lt-ten" x="{}" y="{}" text-anchor="middle">{}</text></a>'.format(
                     goc, ph['so'], ph['so'], x, y, x, y + 6, ph['so'], x, y + 44, e(ph.get('ten-ngan', ph['ten']))))
    if diem:
        x, y = diem[-1]
        h.append('<g class="lt-co"><path d="M{},{} v-46" fill="none"/><path d="M{},{} l26,9 l-26,9 z"/></g>'.format(x + 24, y - 6, x + 24, y - 52))
    h.append('</svg>')
    return ''.join(h)


def ngay_moi(b):
    """Ngày sửa nội dung gần nhất của bài, chỉ trả về khi sau ngày ra mắt kho (để gắn nhãn "Vừa cập nhật")."""
    cn = BAI[b]['meta'].get('cap-nhat', '')
    return cn if la_ngay(cn) and str(cn) > str(CAU_HINH.get('ngay-ra-mat', '')) else ''


def phut_phan(ph):
    return sum(int(BAI[b]['meta'].get('thoi-luong', 0) or 0) for b in ph.get('bai', []) if b in BAI)


def muc_cn(u, goc, day_du=True):
    m = u['meta']
    ctx = NguCanh('cap-nhat/{}.md'.format(u['id']), goc)
    than = khoi(u['than'], ctx)
    lq = ''
    if m.get('bai'):
        lq = '<p class="cn-bai">Đọc thêm trong kho: {}</p>'.format(', '.join(
            '<a href="{}bai/{}.html">{}</a>'.format(goc, b, e(BAI[b]['meta']['tieu-de'])) for b in m['bai'] if b in BAI))
    u['html'] = than
    return ('<li class="cn cn-{loai} cn-{md}" id="{id}" data-cn-id="{id}" data-loai="{loai}">'
            '<p class="cn-dau"><time datetime="{ngay}">{ngayvn}</time><span class="the the-{loai}">{tenloai}</span>{lon}</p>'
            '<h3>{td}</h3>{than}{lq}</li>').format(
        loai=m['loai'], md=m.get('muc-do', 'vua'), id=u['id'], ngay=m['ngay'], ngayvn=ngay_vn(m['ngay']),
        tenloai=e(LOAI_CN[m['loai']]), lon='<span class="the the-lon">Thay đổi lớn</span>' if m.get('muc-do') == 'lon' else '',
        td=e(m['tieu-de']), than=than if day_du else '', lq=lq if day_du else '')


def trang_chu():
    tong = len(THU_TU)
    phut = sum(phut_phan(ph) for ph in MUC_LUC.get('phan', []))
    quet = TRANG_THAI.get('lan-quet-cuoi', '')
    if not la_ngay(quet):
        quet = HOM_NAY.isoformat()
    h = ['<section class="mo-dau"><div class="mo-dau-chu"><h1 class="tua-lon">{}</h1>'.format(e(CAU_HINH.get('khau-hieu', ''))),
         '<p class="dan">{}</p>'.format(e(CAU_HINH.get('mo-ta', ''))),
         '<p class="hanh-dong"><a class="nut nut-chinh" href="bai/{}.html" data-hoc-tiep>Bắt đầu bài đầu tiên</a>'
         '<a class="nut" href="lo-trinh.html">Xem lộ trình học</a></p>'.format(THU_TU[0] if THU_TU else ''),
         '<p class="so-lieu">{} bài học trong {} phần, khoảng {} giờ đọc. Lần đối chiếu nguồn chính thức gần nhất: {}.</p>'.format(
             tong, len(MUC_LUC.get('phan', [])), max(1, round(phut / 60)), ngay_vn(quet)),
         '<p class="tien-do" data-tien-do hidden></p></div>',
         '<div class="mo-dau-hinh">{}<p class="hinh-ghi">Bấm vào một trạm để xem phần đó</p></div></section>'.format(hinh_lo_trinh(''))]
    if CAP_NHAT:
        h.append('<section class="moi-nhat"><div class="mn-dau"><h2>Claude vừa có gì mới</h2>'
                 '<a href="cap-nhat.html">Xem tất cả cập nhật</a></div><ol class="mn-ds">')
        for u in CAP_NHAT[:4]:
            m = u['meta']
            h.append('<li data-cn-id="{}"><time datetime="{}">{}</time><a href="cap-nhat.html#{}">{}</a><span class="cn-dau"><span class="the the-{}">{}</span></span></li>'.format(
                u['id'], m['ngay'], ngay_vn(m['ngay']), u['id'], e(m['tieu-de']), m['loai'], e(LOAI_CN[m['loai']])))
        h.append('</ol></section>')
    h.append('<section class="sach"><h2>Mục lục</h2>')
    for ph in MUC_LUC.get('phan', []):
        h.append('<details class="sach-phan" id="phan-{so}"{mo}><summary><span class="sp-so">Phần {so}</span>'
                 '<span class="sp-ten">{ten}</span><span class="cham"></span><span class="sp-phu">{n} bài, {p} phút</span></summary>'
                 '<p class="sp-ta">{ta}</p><ol>'.format(so=ph['so'], mo=' open' if ph['so'] == 1 else '', ten=e(ph['ten']),
                                                       n=len(ph.get('bai', [])), p=phut_phan(ph), ta=e(ph.get('mo-ta', ''))))
        for b in ph.get('bai', []):
            if b in BAI:
                h.append('<li><a href="bai/{}.html" data-bai="{}" data-cn="{}">{}</a><span class="cham"></span><span class="sp-phu">{} phút</span></li>'.format(
                    b, b, ngay_moi(b), e(BAI[b]['meta']['tieu-de']), e(BAI[b]['meta'].get('thoi-luong', ''))))
        h.append('</ol></details>')
    h.append('</section><section class="tra-cuu"><h2>Tra cứu nhanh</h2><ul>'
             '<li><a href="thu-vien-prompt.html">Thư viện prompt</a><span>{} mẫu câu lệnh chép là dùng được</span></li>'
             '<li><a href="thuat-ngu.html">Từ điển thuật ngữ</a><span>{} khái niệm giải thích bằng lời thường</span></li>'
             '<li><a href="cap-nhat.html">Có gì mới</a><span>{} bản tin, có dẫn nguồn chính thức</span></li>'
             '<li><a href="gioi-thieu.html">Kho này được cập nhật thế nào</a><span>Nguồn, quy trình kiểm chứng và cách theo dõi</span></li>'
             '</ul></section>'.format(len(PROMPT), len(THUAT_NGU), len(CAP_NHAT)))
    trang('index.html', 'chu', '{}: {}'.format(CAU_HINH.get('ten', ''), CAU_HINH.get('khau-hieu', '')), CAU_HINH.get('mo-ta', ''), ''.join(h))


def trang_lo_trinh():
    ctx = NguCanh('muc-luc.json', '')
    h = ['<header class="trang-dau"><h1>Lộ trình học</h1><p class="tom-tat">Đi lần lượt từ Phần 1, hoặc chọn một lộ trình ngắn theo nhu cầu. '
         'Tiến độ được lưu ngay trên trình duyệt của bạn.</p><p class="tien-do" data-tien-do hidden></p></header>']
    lt = MUC_LUC.get('lo-trinh-goi-y', [])
    if lt:
        h.append('<section class="goi-y"><h2 id="lo-trinh-goi-y">Lộ trình gợi ý theo nhu cầu</h2><div class="gy-luoi">')
        for x in lt:
            p = sum(int(BAI[b]['meta'].get('thoi-luong', 0) or 0) for b in x['bai'] if b in BAI)
            h.append('<section class="gy"><h3>{}</h3><p class="gy-ai">{}</p><p class="gy-phu">{} bài, khoảng {} phút</p><ol>{}</ol></section>'.format(
                e(x['ten']), e(x.get('cho-ai', '')), len(x['bai']), p, ''.join(
                    '<li><a href="bai/{}.html" data-bai="{}">{}</a></li>'.format(b, b, e(BAI[b]['meta']['tieu-de'])) for b in x['bai'] if b in BAI)))
        h.append('</div></section>')
    h.append('<section class="lt-day-du"><h2 id="toan-bo">Toàn bộ lộ trình</h2>')
    for ph in MUC_LUC.get('phan', []):
        h.append('<section class="lt-phan" id="phan-{}" data-phan="{}"><p class="lt-cap">{}</p><h3><span>Phần {}</span> {}</h3>'
                 '<p>{}</p>{}<ol class="lt-bai">'.format(
                     ph['so'], ph['so'], e(ph.get('cap-do', '')), ph['so'], e(ph['ten']), noi_dong(ph.get('mo-ta', ''), ctx),
                     '<p class="lt-dat"><strong>Sau phần này:</strong> {}</p>'.format(noi_dong(ph['ket-qua'], ctx)) if ph.get('ket-qua') else ''))
        for b in ph.get('bai', []):
            if b in BAI:
                m = BAI[b]['meta']
                h.append('<li><a href="bai/{}.html" data-bai="{}" data-cn="{}">{}</a><span class="lt-tom">{}</span><span class="sp-phu">{} phút</span></li>'.format(
                    b, b, ngay_moi(b), e(m['tieu-de']), e(m['tom-tat']), e(m.get('thoi-luong', ''))))
        h.append('</ol></section>')
    h.append('</section><p class="xoa-tien-do"><button type="button" class="nut nut-nho" data-xoa-tien-do>Xóa tiến độ học đã lưu</button></p>')
    trang('lo-trinh.html', 'lo-trinh', 'Lộ trình học', 'Lộ trình tự học Claude từ nhập môn tới làm chủ, kèm các lộ trình ngắn theo nhu cầu.', ''.join(h))


def trang_cap_nhat():
    kenh = CAU_HINH.get('kenh-theo-doi', [])
    h = ['<header class="trang-dau"><h1>Có gì mới</h1><p class="tom-tat">Những thay đổi của Claude đáng để người học biết, viết lại bằng lời thường và luôn kèm nguồn chính thức. '
         'Mỗi bản tin được gắn vào đúng bài học liên quan.</p></header>',
         '<section class="theo-doi"><h2 id="theo-doi">Theo dõi cập nhật</h2><ul>']
    h.append('<li><a href="feed.xml">Nguồn tin RSS</a><span>Dán địa chỉ này vào ứng dụng đọc tin (Feedly, Inoreader...) để nhận bản tin mới.</span></li>')
    for k in kenh:
        h.append('<li><a href="{}" target="_blank" rel="noopener noreferrer">{}</a><span>{}</span></li>'.format(e(k.get('url', '')), e(k.get('ten', '')), e(k.get('mo-ta', ''))))
    h.append('</ul><p class="td-ghi">Trang này cũng tự đánh dấu các bản tin xuất hiện sau lần ghé thăm gần nhất của bạn.</p></section>')
    h.append('<div class="loc" data-loc-cn><span>Lọc theo loại:</span><button type="button" class="loc-nut chon" data-loai="">Tất cả</button>')
    co = []
    for u in CAP_NHAT:
        if u['meta']['loai'] not in co:
            co.append(u['meta']['loai'])
    for k in LOAI_CN:
        if k in co:
            h.append('<button type="button" class="loc-nut" data-loai="{}">{}</button>'.format(k, e(LOAI_CN[k])))
    h.append('</div>')
    thang = None
    for u in CAP_NHAT:
        t = u['meta']['ngay'][:7]
        if t != thang:
            if thang:
                h.append('</ol>')
            thang = t
            h.append('<h2 class="cn-thang" id="thang-{}">Tháng {}/{}</h2><ol class="cn-ds">'.format(t, int(t[5:7]), t[:4]))
        h.append(muc_cn(u, ''))
    if thang:
        h.append('</ol>')
    trang('cap-nhat.html', 'cap-nhat', 'Có gì mới', 'Nhật ký cập nhật: các thay đổi mới của Claude, có nguồn chính thức, gắn với bài học liên quan.', ''.join(h))


def nap_thuat_ngu():
    p = ND / 'thuat-ngu.md'
    if not p.exists():
        return
    _, than = tach_dau(doc(p), p.name)
    for khoi_tn in re.split(r'^##\s+', than, flags=re.M)[1:]:
        dong = khoi_tn.split('\n')
        ten, xem, dn = dong[0].strip(), [], []
        for d in dong[1:]:
            m = re.match(r'^xem:\s*(.*)$', d.strip())
            if m:
                xem = [x.strip() for x in m.group(1).split(',') if x.strip()]
            elif d.strip():
                dn.append(d.strip())
        for b in xem:
            if b not in BAI:
                LOI.append('thuat-ngu.md: mục "{}" trỏ tới bài "{}" không tồn tại'.format(ten, b))
        THUAT_NGU.append({'ten': ten, 'dn': ' '.join(dn), 'xem': [b for b in xem if b in BAI]})
    THUAT_NGU.sort(key=lambda x: bo_dau(x['ten']).lower())


def trang_thuat_ngu():
    ctx = NguCanh('thuat-ngu.md', '')
    h = ['<header class="trang-dau"><h1>Từ điển thuật ngữ</h1><p class="tom-tat">{} khái niệm hay gặp khi dùng Claude, giải thích bằng lời thường.</p>'
         '<p class="loc-o"><label for="loc-tn">Lọc nhanh</label><input id="loc-tn" type="search" placeholder="Gõ từ cần tra, có dấu hay không dấu đều được" data-loc-muc autocomplete="off"></p></header><dl class="tu-dien">'.format(len(THUAT_NGU))]
    for t in THUAT_NGU:
        xem = ''
        if t['xem']:
            xem = '<span class="td-xem">Xem bài: {}</span>'.format(', '.join('<a href="bai/{}.html">{}</a>'.format(b, e(BAI[b]['meta']['tieu-de'])) for b in t['xem']))
        t['html'] = noi_dong(t['dn'], ctx)
        h.append('<div class="td-muc" id="{}" data-muc="{}"><dt>{}</dt><dd>{}{}</dd></div>'.format(
            slug(t['ten']), e(bo_dau(t['ten'] + ' ' + t['dn']).lower()), e(t['ten']), t['html'], xem))
    h.append('</dl><p class="trong" data-trong hidden>Không có mục nào khớp. Thử từ khác hoặc xóa ô lọc.</p>')
    trang('thuat-ngu.html', 'thuat-ngu', 'Từ điển thuật ngữ', 'Giải thích các thuật ngữ hay gặp khi dùng Claude bằng tiếng Việt dễ hiểu.', ''.join(h))


def trang_prompt():
    h = ['<header class="trang-dau"><h1>Thư viện prompt</h1><p class="tom-tat">{} mẫu câu lệnh gom từ các bài học. Chép về, thay phần trong ngoặc vuông bằng thông tin của bạn rồi dán vào Claude.</p>'
         '<p class="loc-o"><label for="loc-pr">Lọc nhanh</label><input id="loc-pr" type="search" placeholder="Ví dụ: email, tóm tắt, ôn thi" data-loc-muc autocomplete="off"></p></header>'.format(len(PROMPT))]
    for ph in MUC_LUC.get('phan', []):
        ds = [p for p in PROMPT if p['bai'] and BAI[p['bai']]['phan'] is ph]
        if not ds:
            continue
        h.append('<section class="pr-phan"><h2 id="phan-{}">Phần {}: {}</h2>'.format(ph['so'], ph['so'], e(ph['ten'])))
        for p in ds:
            than = re.sub(r'\[[^\[\]\n]{1,120}\]', lambda m: '<span class="cho-dien">{}</span>'.format(m.group(0)), e(p['chu']))
            h.append('<div class="pr-muc" data-muc="{}"><figure class="bang-den" data-prompt><figcaption><span class="bd-ten">{}</span>'
                     '<button type="button" class="nut-chep" data-chep>Chép prompt</button></figcaption><pre class="bd-chu">{}</pre></figure>'
                     '<p class="pr-tu">Từ bài <a href="bai/{}.html">{}</a>{}</p></div>'.format(
                         e(bo_dau(p['tieu-de'] + ' ' + p['chu'] + ' ' + BAI[p['bai']]['meta']['tieu-de']).lower()),
                         e(p['tieu-de'] or 'Prompt mẫu'), than, p['bai'], e(BAI[p['bai']]['meta']['tieu-de']),
                         '. ' + e(p['khi-dung']) if p['khi-dung'] else ''))
        h.append('</section>')
    h.append('<p class="trong" data-trong hidden>Không có mẫu nào khớp. Thử từ khác hoặc xóa ô lọc.</p>')
    trang('thu-vien-prompt.html', 'prompt', 'Thư viện prompt', 'Các mẫu prompt tiếng Việt cho học tập, công việc, sáng tạo và đời sống, chép là dùng được.', ''.join(h))


def trang_phu():
    for p in sorted((ND / 'trang').glob('*.md')):
        meta, than = tach_dau(doc(p), 'trang/' + p.name)
        ctx = NguCanh('trang/' + p.name, '')
        noi = khoi(than, ctx)
        trang(p.stem + '.html', 'phu', meta.get('tieu-de', p.stem), meta.get('tom-tat', ''),
              '<article class="bai bai-phu"><header class="bai-dau"><h1>{}</h1><p class="tom-tat">{}</p></header><div class="bai-than">{}</div></article>'.format(
                  e(meta.get('tieu-de', p.stem)), e(meta.get('tom-tat', '')), noi))
    goc404 = ''
    m = re.match(r'^https?://[^/]+(/.*)?$', CAU_HINH.get('url-goc', '').strip())
    if m:
        goc404 = (m.group(1) or '/').rstrip('/') + '/'
    trang('404.html', 'phu', 'Không tìm thấy trang', 'Trang bạn tìm không còn ở địa chỉ này.',
          '<article class="bai bai-phu"><header class="bai-dau"><h1>Không tìm thấy trang này</h1><p class="tom-tat">Có thể bài đã được đổi tên hoặc gộp vào bài khác khi kho cập nhật.</p></header>'
          '<div class="bai-than"><p>Hãy thử <a href="{0}index.html">về trang chủ</a>, mở <a href="{0}lo-trinh.html">lộ trình học</a>, hoặc bấm nút tìm kiếm ở đầu trang.</p></div></article>'.format(goc404),
          goc=goc404)


# ---------------------------------------------------------------- dữ liệu kèm
def du_lieu():
    tim = []
    for b in THU_TU:
        bai = BAI[b]
        tim.append({'l': 'Bài {}'.format(bai['so']), 't': bai['meta']['tieu-de'], 'u': 'bai/{}.html'.format(b),
                    'm': bai['meta']['tom-tat'], 'k': ' '.join(bai['meta'].get('tu-khoa', []) if isinstance(bai['meta'].get('tu-khoa'), list) else []),
                    'x': van_ban(bai['html'])[:6000]})
    for t in THUAT_NGU:
        tim.append({'l': 'Thuật ngữ', 't': t['ten'], 'u': 'thuat-ngu.html#' + slug(t['ten']), 'm': van_ban(t.get('html', ''))[:200], 'k': '', 'x': ''})
    for u in CAP_NHAT:
        tim.append({'l': 'Cập nhật {}'.format(ngay_vn(u['meta']['ngay'])), 't': u['meta']['tieu-de'], 'u': 'cap-nhat.html#' + u['id'],
                    'm': van_ban(u.get('html', ''))[:200], 'k': '', 'x': van_ban(u.get('html', ''))[:1500]})
    for k in ('lo-trinh', 'thu-vien-prompt', 'thuat-ngu', 'cap-nhat', 'gioi-thieu'):
        tim.append({'l': 'Trang', 't': TEN_TRANG[k], 'u': TRANG_RIENG[k], 'm': '', 'k': '', 'x': ''})
    js_tim = 'window.__TIM=' + json.dumps(tim, ensure_ascii=False, separators=(',', ':')) + ';'
    ghi('assets/du-lieu-tim-kiem.js', js_tim)
    cn = [{'id': u['id'], 'n': u['meta']['ngay']} for u in CAP_NHAT[:60]]
    ds_bai = [{'id': b, 'p': BAI[b]['phan']['so'], 't': BAI[b]['meta']['tieu-de']} for b in THU_TU]
    kho = {'cn': cn, 'bai': ds_bai, 'v': hashlib.sha1(js_tim.encode('utf-8')).hexdigest()[:8]}
    ghi('assets/du-lieu-kho.js', 'window.__KHO=' + json.dumps(kho, ensure_ascii=False, separators=(',', ':')) + ';')


def rss():
    url_goc = CAU_HINH.get('url-goc', '').rstrip('/')
    if not url_goc:
        CANH_BAO.append('Chưa điền "url-goc" trong cau-hinh.json: feed.xml tạm dùng liên kết tương đối, hãy điền địa chỉ website sau khi đưa lên hosting')
    goc = (url_goc + '/') if url_goc else ''
    muc = []
    for u in CAP_NHAT[:40]:
        d = datetime.date.fromisoformat(u['meta']['ngay'])
        tg = datetime.datetime(d.year, d.month, d.day, 8, 0, tzinfo=datetime.timezone(datetime.timedelta(hours=7)))
        muc.append('<item><title>{}</title><link>{}cap-nhat.html#{}</link><guid isPermaLink="false">{}</guid><pubDate>{}</pubDate>'
                   '<category>{}</category><description>{}</description></item>'.format(
                       e(u['meta']['tieu-de']), e(goc), u['id'], u['id'], format_datetime(tg), e(LOAI_CN[u['meta']['loai']]),
                       e(van_ban(u.get('html', ''))[:600])))
    ghi('feed.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>{} - Có gì mới</title><link>{}</link>'
        '<description>{}</description><language>vi</language>{}</channel></rss>\n'.format(
            e(CAU_HINH.get('ten', '')), e(goc or 'index.html'), e(CAU_HINH.get('mo-ta', '')), ''.join(muc)))
    if url_goc:
        trang_ds = ['index.html', 'lo-trinh.html', 'cap-nhat.html', 'thu-vien-prompt.html', 'thuat-ngu.html', 'gioi-thieu.html'] + ['bai/{}.html'.format(b) for b in THU_TU]
        ghi('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{}</urlset>\n'.format(
            ''.join('<url><loc>{}/{}</loc></url>'.format(e(url_goc), t) for t in trang_ds)))
        ghi('robots.txt', 'User-agent: *\nAllow: /\nSitemap: {}/sitemap.xml\n'.format(url_goc))


def tai_nguyen():
    css = doc(GD / 'phong-chu.css') + '\n' + doc(GD / 'app.css')
    js, som = doc(GD / 'app.js'), doc(GD / 'som.js')
    PHIEN_BAN[0] = hashlib.sha1((css + js + som).encode('utf-8')).hexdigest()[:8]
    ghi('assets/app.css', css)
    ghi('assets/app.js', js)
    ghi('assets/som.js', som)
    ghi('assets/favicon.svg', doc(GD / 'favicon.svg'))
    for p in sorted((GD / 'phong-chu').iterdir()):
        ghi('assets/phong-chu/' + p.name, p.read_bytes(), nhi_phan=True)
    KHUON[0] = doc(GD / 'khuon.html')
    ghi('.nojekyll', '')


def kem_theo():
    """Chép nguyên vẹn mọi tệp trong trien-khai/kem-theo/ vào gốc website (ví dụ .htaccess, CNAME)."""
    kem = GOC / 'trien-khai' / 'kem-theo'
    if not kem.is_dir():
        return
    for p in sorted(kem.rglob('*')):
        if not p.is_file() or p.name in ('DOC-TOI.md', 'Thumbs.db', '.DS_Store'):
            continue
        duong = p.relative_to(kem).as_posix()
        if duong in DA_GHI:
            LOI.append('trien-khai/kem-theo/{}: trùng tên với một tệp do công cụ dựng tạo ra, hãy đổi tên hoặc bỏ tệp này'.format(duong))
            continue
        ghi(duong, p.read_bytes(), nhi_phan=True)


def xuat():
    doi = 0
    RA_ = RA[0]
    for duong, noi in DA_GHI.items():
        p = RA_ / duong
        p.parent.mkdir(parents=True, exist_ok=True)
        if not p.exists() or p.read_bytes() != noi:
            p.write_bytes(noi)
            doi += 1
    thua = [p for p in RA_.rglob('*') if p.is_file() and p.relative_to(RA_).as_posix() not in DA_GHI and not p.name.startswith('.')
            and p.name not in ('CNAME', '_headers')]
    for p in thua:
        try:
            p.unlink()
        except Exception:  # noqa  (máy không cho xóa: biến tệp thừa thành trang chuyển hướng)
            if p.suffix == '.html':
                goc = '../' * (len(p.relative_to(RA_).parts) - 1)
                p.write_text('<!doctype html><meta charset="utf-8"><meta http-equiv="refresh" content="0; url={}index.html"><title>Đã chuyển</title><a href="{}index.html">Về trang chủ</a>'.format(goc, goc), encoding='utf-8')
            CANH_BAO.append('Tệp thừa không xóa được: {}/{} (có thể xóa tay)'.format(RA_.name, p.relative_to(RA_).as_posix()))
    return doi


def main():
    for luong in (sys.stdout, sys.stderr):
        try:  # Windows: tránh lỗi bảng mã khi in tiếng Việt ra cửa sổ lệnh hoặc ra tệp
            luong.reconfigure(encoding='utf-8', errors='replace')
        except Exception:  # noqa
            pass
    chi_kiem = '--kiem-tra' in sys.argv
    nap()
    tai_nguyen()
    nap_thuat_ngu()
    dung_bai()
    if not LOI:
        for b in THU_TU:
            trang_bai(b)
        trang_lo_trinh()
        trang_cap_nhat()
        trang_thuat_ngu()
        trang_prompt()
        trang_phu()
        trang_chu()
        du_lieu()
        rss()
        kem_theo()
    for c in CANH_BAO:
        print('CẢNH BÁO: ' + c)
    if LOI:
        for l in LOI:
            print('LỖI: ' + l)
        print('\nCó {} lỗi. Chưa ghi gì ra website. Hãy sửa rồi chạy lại.'.format(len(LOI)))
        return 1
    if chi_kiem:
        print('Nội dung hợp lệ: {} bài, {} bản tin, {} thuật ngữ, {} prompt. ({} cảnh báo)'.format(len(THU_TU), len(CAP_NHAT), len(THUAT_NGU), len(PROMPT), len(CANH_BAO)))
        return 0
    doi = xuat()
    print('Đã dựng xong: {} bài, {} bản tin, {} thuật ngữ, {} prompt; {} tệp trong {}/ ({} tệp thay đổi). {} cảnh báo.'.format(
        len(THU_TU), len(CAP_NHAT), len(THUAT_NGU), len(PROMPT), len(DA_GHI), RA[0].name, doi, len(CANH_BAO)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
