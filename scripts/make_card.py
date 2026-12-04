"""引用カードを作る。

使い方:
  python3 scripts/make_card.py "<引用>" "<記事タイトル>" cards/YYYY-MM-DD.png
  python3 scripts/make_card.py "<引用>" "<記事タイトル>" cards/YYYY-MM-DD.png --bg backgrounds/xxx.png

--bg を付けると、背景画像をカード右側に敷き、左の紙色の面に引用を載せる。
背景画像は文字を含まないもの（引用の文字は必ずこのスクリプトが描く）。
"""
import argparse
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1200, 675
BG = (244, 241, 234)
INK = (34, 34, 34)
SUB = (110, 104, 96)
ACCENT = (150, 60, 45)

SERIF = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Medium.ttc"
SANS = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
SANS_M = "/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc"
SANS_B = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
SERIF_B = "/usr/share/fonts/opentype/noto/NotoSerifCJK-SemiBold.ttc"

NO_START = set("、。，．・：；？！ー」』）】〕…‥ぁぃぅぇぉっゃゅょァィゥェォッャュョ")
NO_END = set("「『（【〔")
BREAK_AFTER = set("、。」』をはがのにでともへやて")
NO_LEAD = set("にをはがのでともへやてだ")
# looks like a particle break but is inside a word (e.g. 「でき」る)
BAD_PAIRS = {("で", "き")}


def wrap(text, font, max_w, draw):
    lines = []
    for para in text.split("\n"):
        line = ""
        for ch in para:
            if draw.textlength(line + ch, font=font) <= max_w:
                line += ch
                continue
            # prefer breaking right after punctuation or a particle
            for back in range(0, 7):
                pos = len(line) - back
                if pos <= 0:
                    break
                nxt = (line[pos:] + ch)[0]
                if (line[pos - 1] in BREAK_AFTER and nxt not in NO_START and nxt not in NO_LEAD
                        and (line[pos - 1], nxt) not in BAD_PAIRS):
                    ch = line[pos:] + ch
                    line = line[:pos]
                    break
            else:
                if ch in NO_START and line:
                    ch = line[-1] + ch
                    line = line[:-1]
                if line and line[-1] in NO_END:
                    ch = line[-1] + ch
                    line = line[:-1]
            lines.append(line)
            line = ch
        lines.append(line)
    return lines


def orphan(text, font, max_w, draw):
    """True if any paragraph would end with a stray 1-3 character line (e.g. 「か。」)."""
    for para in text.split("\n"):
        pl = wrap(para, font, max_w, draw)
        if len(pl) > 1 and len(pl[-1]) <= 3:
            return True
    return False


def cover(src, w, h, focus_x=0.5):
    """Scale src to cover w x h, cropping around focus_x (0=left, 1=right)."""
    sw, sh = src.size
    s = max(w / sw, h / sh)
    nw, nh = int(sw * s + 0.5), int(sh * s + 0.5)
    src = src.resize((nw, nh), Image.LANCZOS)
    x = int((nw - w) * focus_x)
    y = (nh - h) // 2
    return src.crop((x, y, x + w, y + h))


def base_with_bg(bg_path, focus_x):
    """Paper on the left, background image on the right, with a soft fade between."""
    img = Image.new("RGB", (W, H), BG)
    img_x = 660  # image starts here; a soft fade runs over its left edge
    pic = cover(Image.open(bg_path).convert("RGB"), W - img_x, H, focus_x)
    img.paste(pic, (img_x, 0))
    fade = 120
    mask = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(mask)
    for i in range(fade):
        # paper opacity falls from 255 to 0 across the fade band
        a = int(255 * (1 - i / fade) ** 1.6)
        md.line([(img_x + i, 0), (img_x + i, H)], fill=a)
    md.rectangle([0, 0, img_x - 1, H], fill=255)
    paper = Image.new("RGB", (W, H), BG)
    return Image.composite(paper, img, mask), img_x


LABEL = None   # None -> note「title」; "book" -> 『title』
AUTHOR = "並木 将仁"


def label(title):
    return "『" + title + "』" if LABEL == "book" else "note「" + title + "」"


def make(quote, title, out, bg=None, focus_x=0.5):
    if bg:
        img, img_x = base_with_bg(bg, focus_x)
        left, right = 80, img_x + 10
        sizes = (44, 42, 40, 38, 36, 34, 32, 30)
    else:
        img = Image.new("RGB", (W, H), BG)
        left, right = 110, W - 110
        sizes = (52, 48, 44, 40, 36, 32)
    d = ImageDraw.Draw(img)
    max_w = right - left

    # size the quote to fit
    for size in sizes:
        qf = ImageFont.truetype(SERIF, size)
        lines = wrap(quote, qf, max_w, d)
        lh = int(size * 1.7)
        if len(lines) * lh <= 330 and not orphan(quote, qf, max_w, d):
            break

    # opening mark
    mark = ImageFont.truetype(SERIF, 120)
    d.text((left - 12, 40), "“", font=mark, fill=ACCENT)

    block_h = len(lines) * lh
    y = 150 + (330 - block_h) // 2
    for ln in lines:
        d.text((left, y), ln, font=qf, fill=INK)
        y += lh

    # footer
    d.line([(left, 540), (left + 60, 540)], fill=ACCENT, width=3)
    af = ImageFont.truetype(SANS, 24)
    author = AUTHOR
    if bg:
        # title (up to 2 lines) and author, all on the paper side
        for ts in (22, 21, 20):
            tf = ImageFont.truetype(SANS_M, ts)
            t_lines = wrap(label(title), tf, max_w, d)
            if len(t_lines) == 1 or len(t_lines[-1]) > 3:
                break
        if len(t_lines) > 2:
            t_lines = t_lines[:2]
            t_lines[1] = t_lines[1][:-1] + "…"
        ty = 556
        for tl in t_lines:
            d.text((left, ty), tl, font=tf, fill=SUB)
            ty += 32
        d.text((left, ty + 4), author, font=ImageFont.truetype(SANS, 20), fill=SUB)
    else:
        tf = ImageFont.truetype(SANS_M, 26)
        t_lines = wrap(label(title), tf, max_w - 260, d)
        d.text((left, 562), t_lines[0] + ("…" if len(t_lines) > 1 else ""), font=tf, fill=SUB)
        aw = d.textlength(author, font=af)
        d.text((right - aw, 564), author, font=af, fill=SUB)

    img.save(out, "PNG", optimize=True)


def make_full(quote, title, out, bg, focus_x=0.5, font="sans"):
    """Full-bleed background, darkened, with the quote in white across the middle."""
    pic = cover(Image.open(bg).convert("RGB"), W, H, focus_x)
    # darken evenly, then a little more through the centre band where the quote sits
    shade = Image.new("L", (W, H), 0)
    sd = ImageDraw.Draw(shade)
    for y in range(H):
        t = abs(y - H * 0.5) / (H * 0.5)          # 0 at centre, 1 at edges
        sd.line([(0, y), (W, y)], fill=int(105 - 45 * t))
    img = Image.composite(Image.new("RGB", (W, H), (8, 14, 18)), pic, shade)
    d = ImageDraw.Draw(img)

    left, right = 90, W - 90
    max_w = right - left
    face = SANS_B if font == "sans" else SERIF_B
    for size in (46, 44, 42, 40, 38, 36, 34, 32):
        qf = ImageFont.truetype(face, size)
        lines = wrap(quote, qf, max_w, d)
        lh = int(size * 1.65)
        if len(lines) * lh <= 300 and not orphan(quote, qf, max_w, d):
            break
    block_h = len(lines) * lh
    y = (H - block_h) // 2
    for ln in lines:
        lw = d.textlength(ln, font=qf)
        x = (W - lw) / 2
        # soft shadow keeps white text readable on bright patches
        d.text((x + 2, y + 2), ln, font=qf, fill=(0, 0, 0))
        d.text((x, y), ln, font=qf, fill=(250, 250, 247))
        y += lh

    # top-left: article title, bottom-right: author
    tf = ImageFont.truetype(SANS_M, 24)
    t_lines = wrap(label(title), tf, max_w, d)
    d.text((56, 40), t_lines[0] + ("…" if len(t_lines) > 1 else ""), font=tf, fill=(235, 235, 230))
    af = ImageFont.truetype(SANS, 22)
    author = AUTHOR
    aw = d.textlength(author, font=af)
    d.text((W - 56 - aw, H - 64), author, font=af, fill=(225, 225, 220))
    img.save(out, "PNG", optimize=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("quote")
    p.add_argument("title")
    p.add_argument("out")
    p.add_argument("--bg", help="背景画像（文字なし）。省略時は無地のカード")
    p.add_argument("--focus", type=float, default=0.5,
                   help="背景を切り抜くときの横位置（0=左寄せ, 1=右寄せ）")
    p.add_argument("--layout", choices=["split", "full"], default="split",
                   help="split=左に紙・右に画像 / full=画像を全面に敷き白文字")
    p.add_argument("--font", choices=["sans", "serif"], default="sans",
                   help="full のときの引用の書体")
    p.add_argument("--book", action="store_true",
                   help="書籍の引用カード。題名を『』で囲む（note「」を付けない）")
    p.add_argument("--author", default="並木 将仁",
                   help="右下／下部の著者表記（例：「R.チェスナット 他／並木将仁 監訳」）")
    a = p.parse_args()
    LABEL = "book" if a.book else None
    AUTHOR = a.author
    if a.bg and a.layout == "full":
        make_full(a.quote, a.title, a.out, a.bg, a.focus, a.font)
    else:
        make(a.quote, a.title, a.out, a.bg, a.focus)
