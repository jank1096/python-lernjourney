#!/usr/bin/env python3
"""
Compositor - DER MORGEN Karussell.

Nimmt die AI-generierten Bilder aus ./assets/ und baut daraus 6 upload-fertige
Split-Screen-Slides (1080x1350) in Marken-Optik: oben Winner, unten Loser,
Textzeile im Mittelband, Wasserzeichen @jan.kuepper96.

Erwartete Dateien in assets/ (jpg oder png), fehlende werden als Platzhalter
gerendert, damit man das Layout sofort sieht:
  hook_top hook_bottom  s2_top s2_bottom  s3_top s3_bottom
  s4_top s4_bottom  s5_top s5_bottom  cta

Aufruf: python3 build_morning.py  ->  out/slide_01.png ... slide_06.png
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1350
BAND_TOP, BAND_BOT = 600, 750          # Mittelband
BG = (11, 11, 12)
WHITE = (242, 242, 242)
GOLD = (201, 162, 75)
DIM = (150, 150, 156)
WATERMARK = "@jan.kuepper96"

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
f_line = ImageFont.truetype(FB, 52)
f_time = ImageFont.truetype(FB, 30)
f_tag = ImageFont.truetype(FB, 30)
f_mark = ImageFont.truetype(FR, 26)
f_hero = ImageFont.truetype(FB, 78)
f_sub = ImageFont.truetype(FR, 44)

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
OUT = os.path.join(HERE, "out")

# ---------------------------------------------------------------- Bild laden
def load(key, w, h, label):
    path = None
    for ext in (".jpg", ".jpeg", ".png"):
        p = os.path.join(ASSETS, key + ext)
        if os.path.exists(p):
            path = p
            break
    if path is None:                                    # Platzhalter
        tile = Image.new("RGB", (w, h), (26, 26, 30))
        d = ImageDraw.Draw(tile)
        for x in range(0, w, 48):                       # dezentes Raster
            d.line([(x, 0), (x, h)], fill=(32, 32, 37))
        d.text((w / 2, h / 2), f"[ {label} ]", font=f_time, fill=(96, 96, 102),
               anchor="mm")
        return tile
    img = Image.open(path).convert("RGB")               # cover-fit (fuellen+croppen)
    src_r, dst_r = img.width / img.height, w / h
    if src_r > dst_r:
        nw = int(img.height * dst_r)
        img = img.crop(((img.width - nw) // 2, 0, (img.width - nw) // 2 + nw, img.height))
    else:
        nh = int(img.width / dst_r)
        img = img.crop((0, (img.height - nh) // 2, img.width, (img.height - nh) // 2 + nh))
    return img.resize((w, h))

def scrim(img, box, direction="top", strength=170):
    """Dunkler Verlauf fuer Textlesbarkeit."""
    x0, y0, x1, y1 = box
    ov = Image.new("RGBA", (x1 - x0, y1 - y0), (0, 0, 0, 0))
    px = ov.load()
    span = (y1 - y0)
    for j in range(span):
        a = int(strength * (1 - j / span)) if direction == "top" else int(strength * (j / span))
        for i in range(x1 - x0):
            px[i, j] = (0, 0, 0, a)
    img.paste(Image.alpha_composite(
        img.crop(box).convert("RGBA"), ov).convert("RGB"), (x0, y0))

def tag(d, x, y, txt, color):
    w = f_tag.getlength(txt)
    d.rectangle([x - 16, y - 10, x + w + 16, y + 42], fill=(0, 0, 0))
    d.text((x, y), txt, font=f_tag, fill=color, anchor="la")

def watermark(img):
    d = ImageDraw.Draw(img)
    d.text((W / 2, H - 34), WATERMARK, font=f_mark, fill=(150, 150, 156), anchor="mm")

# ---------------------------------------------------------------- Slide-Typen
def slide_split(top_key, bot_key, time_label, line, tags=True):
    img = Image.new("RGB", (W, H), BG)
    top = load(top_key, W, BAND_TOP, f"TOP {time_label}")
    bot = load(bot_key, W, H - BAND_BOT, f"BOTTOM {time_label}")
    if tags:
        scrim(top, (0, 0, W, 120), "top")
        scrim(bot, (0, 0, W, 120), "top")
    img.paste(top, (0, 0))
    img.paste(bot, (0, BAND_BOT))
    d = ImageDraw.Draw(img)
    if tags:
        tag(d, 40, 34, "WINNER", GOLD)
        tag(d, 40, BAND_BOT + 34, "LOSER", DIM)
    # Mittelband
    d.rectangle([0, BAND_TOP, W, BAND_BOT], fill=BG)
    if time_label:
        d.text((W / 2, BAND_TOP + 40), time_label, font=f_time, fill=GOLD, anchor="mm")
    d.text((W / 2, BAND_TOP + 100), line, font=f_line, fill=WHITE, anchor="mm")
    watermark(img)
    return img

def slide_full(img_key, title, subtitle):
    img = Image.new("RGB", (W, H), BG)
    bg = load(img_key, W, H, "CTA")
    scrim(bg, (0, H - 620, W, H), "bottom", 210)
    img.paste(bg, (0, 0))
    d = ImageDraw.Draw(img)
    d.text((W / 2, H - 380), title, font=f_hero, fill=WHITE, anchor="mm")
    d.text((W / 2, H - 250), subtitle, font=f_sub, fill=(200, 200, 206), anchor="mm")
    d.text((W / 2, H - 150), "Save this  ·  Follow " + WATERMARK, font=f_sub,
           fill=GOLD, anchor="mm")
    return img

def slide_hook():
    img = slide_split("hook_top", "hook_bottom", None, "", tags=True)
    d = ImageDraw.Draw(img)
    d.rectangle([0, BAND_TOP - 6, W, BAND_BOT + 6], fill=BG)
    d.text((W / 2, BAND_TOP + 46), "YOUR FIRST HOUR", font=f_hero, fill=WHITE, anchor="mm")
    d.text((W / 2, BAND_TOP + 116), "decides the other 23.", font=f_sub, fill=DIM, anchor="mm")
    watermark(img)
    return img

# ---------------------------------------------------------------- Build
def main():
    os.makedirs(OUT, exist_ok=True)
    slides = [
        slide_hook(),
        slide_split("s2_top", "s2_bottom", "05:00", "One got up. One negotiated."),
        slide_split("s3_top", "s3_bottom", "05:30", "One moved. One postponed."),
        slide_split("s4_top", "s4_bottom", "06:15", "One fed his focus. One fed the feed."),
        slide_split("s5_top", "s5_bottom", "06:45", "One prepared. One reacted."),
        slide_full("cta", "Which one were you?", "Someday is not a day of the week."),
    ]
    for i, s in enumerate(slides, 1):
        s.save(os.path.join(OUT, f"slide_{i:02d}.png"))
    print(f"{len(slides)} Slides -> {OUT}")


if __name__ == "__main__":
    main()
