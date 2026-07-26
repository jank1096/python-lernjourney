#!/usr/bin/env python3
"""
Karussell "WINNER vs LOSER MINDSET" - Entscheidungen im Leben.

Erzeugt 8 Slides (1080x1350, 4:5) in identischer Marken-Optik zur
SOMEDAY/DAY-ONE-Reihe: schwarze Flaeche, gesperrte Serife, Wasserzeichen.
Oben = Winner-Choice (hell, fett), unten = Loser-Choice (gedaempft).
Der Kontrast hell/verblasst ist selbst schon die Polarisierung - bleibt
edel statt Meme.

Slide 1  Hook
Slide 2-7 sechs Entscheidungspaare
Slide 8  Call-to-Action (Save + Follow), hakt zurueck an "Day One"

Ausgabe: slide_01.png ... slide_08.png
"""
import os
from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------------------- Konfiguration
W, H = 1080, 1350
BG = (11, 11, 12)
WHITE = (242, 242, 242)
GOLD = (201, 162, 75)      # dezenter Akzent fuer "WINNER"
DIM = (108, 108, 114)      # gedaempft fuer "LOSER"
RULE = (58, 58, 62)
MARGIN = 96

WATERMARK = "@jan.kuepper96"

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"

f_choice_w = ImageFont.truetype(FB, 74)    # Winner-Choice (fett)
f_choice_l = ImageFont.truetype(FR, 66)    # Loser-Choice (regular)
f_label = ImageFont.truetype(FB, 34)       # WINNER / LOSER
f_vs = ImageFont.truetype(FR, 40)
f_mark = ImageFont.truetype(FR, 30)
f_hero = ImageFont.truetype(FB, 128)       # Hook gross
f_cta = ImageFont.truetype(FB, 92)         # CTA-Frage (etwas kleiner, kein Overlap)
f_sub = ImageFont.truetype(FR, 46)
f_kicker = ImageFont.truetype(FB, 36)

# ---------------------------------------------------------------- Inhalte
DECISIONS = [
    ("Trains when it rains.",        "Waits for perfect conditions."),
    ("Ships it at eighty percent.",  "Polishes it into nothing."),
    ("Eats for the goal.",           "Eats for the mood."),
    ("Books the race first.",        "Waits until he feels ready."),
    ("Turns the phone off.",         "Blames the algorithm."),
    ("Chooses day one.",             "Keeps saying someday."),
]

# ---------------------------------------------------------------- Helfer
def draw_tracked_center(d, cy, txt, font, fill, track, y_is_mid=True):
    """Zentriert eine gesperrte Zeile horizontal; cy = Mittellinie (oder top)."""
    widths = [font.getlength(c) for c in txt]
    total = sum(widths) + track * (len(txt) - 1) if txt else 0
    x = (W - total) / 2
    asc, desc = font.getmetrics()
    y = cy - (asc + desc) / 2 if y_is_mid else cy
    for c, wc in zip(txt, widths):
        d.text((x, y), c, font=font, fill=fill, anchor="la")
        x += wc + track

def wrap(txt, font, max_w):
    words, lines, cur = txt.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if font.getlength(t) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines

def draw_block_center(d, cy, txt, font, fill, max_w, leading=1.12):
    """Mehrzeiliger, zentrierter Block um Mittellinie cy."""
    lines = wrap(txt, font, max_w)
    asc, desc = font.getmetrics()
    lh = (asc + desc) * leading
    total_h = lh * len(lines)
    y = cy - total_h / 2
    for ln in lines:
        d.text((W / 2, y), ln, font=font, fill=fill, anchor="ma")
        y += lh
    return total_h

def base_canvas():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    # dezente Vignette-Andeutung: dunklerer Rahmen
    d.text((W / 2, H - 60), WATERMARK, font=f_mark, fill=(90, 90, 96), anchor="mm")
    return img, d

# ---------------------------------------------------------------- Slides
def slide_decision(idx_label, winner, loser):
    img, d = base_canvas()
    # obere Haelfte = WINNER
    draw_tracked_center(d, 250, "WINNER", f_label, GOLD, 10)
    d.line([(W / 2 - 34, 300), (W / 2 + 34, 300)], fill=GOLD, width=3)
    draw_block_center(d, 470, winner, f_choice_w, WHITE, W - 2 * MARGIN)
    # Trennlinie + vs
    d.line([(MARGIN, 675), (W - MARGIN, 675)], fill=RULE, width=2)
    d.text((W / 2, 675), "vs", font=f_vs, fill=DIM, anchor="mm")
    # untere Haelfte = LOSER
    draw_tracked_center(d, 855, "LOSER", f_label, DIM, 10)
    draw_block_center(d, 1050, loser, f_choice_l, DIM, W - 2 * MARGIN)
    # kleiner Fortschritt oben rechts
    d.text((W - MARGIN, 90), idx_label, font=f_mark, fill=(120, 120, 126), anchor="ra")
    return img

def slide_hook():
    img, d = base_canvas()
    draw_tracked_center(d, 300, "MINDSET", f_kicker, GOLD, 12)
    d.text((W / 2, 560), "WINNER", font=f_hero, fill=WHITE, anchor="mm")
    d.text((W / 2, 690), "vs", font=f_sub, fill=DIM, anchor="mm")
    d.text((W / 2, 820), "LOSER", font=f_hero, fill=DIM, anchor="mm")
    draw_block_center(d, 1080, "The gap is not talent. It is six decisions.",
                      f_sub, (170, 170, 176), W - 2 * MARGIN)
    d.text((W / 2, 1200), "swipe →", font=f_mark, fill=GOLD, anchor="mm")
    return img

def slide_cta():
    img, d = base_canvas()
    draw_tracked_center(d, 300, "EVERY DAY YOU CHOOSE ONE", f_kicker, GOLD, 6)
    draw_block_center(d, 560, "Which side were you today?", f_cta, WHITE, W - 2 * MARGIN)
    draw_block_center(d, 820, "Someday is not a day of the week. Choose day one.",
                      f_sub, (170, 170, 176), W - 2 * MARGIN)
    d.line([(W / 2 - 120, 1000), (W / 2 + 120, 1000)], fill=RULE, width=2)
    draw_block_center(d, 1110, "Save this. Follow @jan.kuepper96", f_sub, WHITE, W - 2 * MARGIN)
    return img

# ---------------------------------------------------------------- Build
def main():
    here = os.path.dirname(os.path.abspath(__file__))
    slides = [slide_hook()]
    for i, (w, l) in enumerate(DECISIONS, start=1):
        slides.append(slide_decision(f"{i}/6", w, l))
    slides.append(slide_cta())
    for i, s in enumerate(slides, start=1):
        s.save(os.path.join(here, f"slide_{i:02d}.png"))
    print(f"{len(slides)} Slides gespeichert in {here}")


if __name__ == "__main__":
    main()
