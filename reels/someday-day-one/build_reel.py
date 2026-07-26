#!/usr/bin/env python3
"""
Reel "SOMEDAY / DAY ONE" - kinetische Typografie.

Rendert eine 1080x1920 / 30fps / 15s MP4 mit stummer Tonspur, frame-genau
nach dem Storyboard:

  0.4s  SOMEDAY blendet ein
  3.0s  SOME verblasst, DAY bleibt an exakt derselben Stelle stehen
  5.4s  DAY gleitet in die Mitte, ONE blendet dazu
 10.6s  "Both are the same word. Only one has a date."
        durchgehend das Wasserzeichen unten

Ausgabe:
  someday-day-one.mp4   (upload-fertig, stumme Tonspur)
  cover.jpg             (Frame aus Sekunde 2 = SOMEDAY)

Diese Datei ist die "Quelle" der Reihe. Fuer die naechsten Teile nur WORD_A/
WORD_B und ggf. die Schlusszeile aendern - Schrift, Groesse, Position und
Wasserzeichen bleiben identisch, dadurch wird aus Einzelposts eine Reihe.
"""
import os
import subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import imageio.v2 as imageio
import imageio_ffmpeg

# ---------------------------------------------------------------- Konfiguration
W, H = 1080, 1920
FPS = 30
DURATION = 15.0
N_FRAMES = int(round(DURATION * FPS))

BG = (11, 11, 12)          # dunkles Anthrazit
FG = (245, 245, 245)       # gebrochenes Weiss

# >>> Das Wasserzeichen ist das Einzige, was du anpassen solltest: dein Handle.
WATERMARK = "@jan.kuepper96"
WATERMARK_ALPHA = 96       # dezent, durchgehend

# Elegante Serife mit Sperrung (Letter-Spacing) - passt zur bestehenden
# "DON'T QUIT"-Optik des Kanals, damit die Reihe wie ein Kanal aussieht.
FONT_MAIN = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
FONT_LINE = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SIZE_MAIN = 150
SIZE_LINE = 52
SIZE_MARK = 32
TRACK_MAIN = 14      # Sperrung der Hauptwoerter (px)
TRACK_LINE = 3

f_main = ImageFont.truetype(FONT_MAIN, SIZE_MAIN)
f_line = ImageFont.truetype(FONT_LINE, SIZE_LINE)
f_mark = ImageFont.truetype(FONT_LINE, SIZE_MARK)

# ---------------------------------------------------------------- Wortlayout
# Pro Buchstabe gesetzt (mit Sperrung), damit DAY pixelgenau an derselben
# Stelle bleibt, egal ob SOME sichtbar ist oder DAY spaeter gleitet.
def tracked_width(txt, font, track):
    if not txt:
        return 0.0
    return sum(font.getlength(c) for c in txt) + track * (len(txt) - 1)

w_some = tracked_width("SOME", f_main, TRACK_MAIN)
w_day = tracked_width("DAY", f_main, TRACK_MAIN)
w_one = tracked_width("ONE", f_main, TRACK_MAIN)
gap = tracked_width("N", f_main, TRACK_MAIN)   # Wortabstand in "DAY ONE"
# Gesamtbreite "SOMEDAY": SOME + Sperr-Luecke + DAY
w_someday = w_some + TRACK_MAIN + w_day

Y_MAIN = 820                                    # Oberkante der Hauptwoerter
x_someday = (W - w_someday) / 2                 # SOMEDAY zentriert
x_some = x_someday
x_day_home = x_someday + w_some + TRACK_MAIN    # <- DAY bleibt hier stehen

# Zielbild "DAY ONE", horizontal zentriert
w_dayone = w_day + gap + w_one
x_day_target = (W - w_dayone) / 2
x_one_target = x_day_target + w_day + gap

Y_LINE = 1200                                   # Schlusszeile (2-zeilig)
LINE_1 = "Both are the same word."
LINE_2 = "Only one has a date."

# ---------------------------------------------------------------- Helfer
def clamp01(x):
    return max(0.0, min(1.0, x))

def smoothstep(x):
    x = clamp01(x)
    return x * x * (3 - 2 * x)

def fade(t, start, dur):
    """0 -> 255 zwischen start und start+dur, danach 255."""
    return int(round(255 * smoothstep((t - start) / dur)))

def fade_out(t, start, dur):
    """255 -> 0 zwischen start und start+dur."""
    return int(round(255 * (1 - smoothstep((t - start) / dur))))

def draw_text(base, xy, txt, font, alpha, fill=FG, anchor=None):
    if alpha <= 0:
        return base
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.text(xy, txt, font=font, fill=(fill[0], fill[1], fill[2], alpha), anchor=anchor)
    return Image.alpha_composite(base, layer)

def draw_tracked(base, x, y, txt, font, alpha, track, fill=FG):
    """Zeichnet txt Buchstabe fuer Buchstabe mit Sperrung ab (x, y-Oberkante)."""
    if alpha <= 0:
        return base
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    cx = x
    for c in txt:
        d.text((cx, y), c, font=font, fill=(fill[0], fill[1], fill[2], alpha), anchor="la")
        cx += font.getlength(c) + track
    return Image.alpha_composite(base, layer)

# ---------------------------------------------------------------- ein Frame
def render_frame(t):
    base = Image.new("RGBA", (W, H), BG + (255,))

    # Wasserzeichen (durchgehend, dezent, blendet leicht mit ein)
    wm_a = int(WATERMARK_ALPHA * smoothstep((t - 0.4) / 0.6))
    base = draw_text(base, (W / 2, 1832), WATERMARK, f_mark, wm_a, anchor="mm")

    # --- SOME: erscheint 0.4s, verblasst ab 3.0s
    if t < 3.0:
        a_some = fade(t, 0.4, 0.6)
    else:
        a_some = fade_out(t, 3.0, 0.8)
    base = draw_tracked(base, x_some, Y_MAIN, "SOME", f_main, a_some, TRACK_MAIN)

    # --- DAY: erscheint 0.4s, bleibt bis 5.4 an Home-Position, gleitet dann
    a_day = fade(t, 0.4, 0.6)
    if t < 5.4:
        x_day = x_day_home
    else:
        p = smoothstep((t - 5.4) / 1.0)        # 1s Gleiten, ease-in-out
        x_day = x_day_home + (x_day_target - x_day_home) * p
    base = draw_tracked(base, x_day, Y_MAIN, "DAY", f_main, a_day, TRACK_MAIN)

    # --- ONE: blendet waehrend des Gleitens dazu (ab 5.9s)
    a_one = fade(t, 5.9, 0.8)
    base = draw_tracked(base, x_one_target, Y_MAIN, "ONE", f_main, a_one, TRACK_MAIN)

    # --- Schlusszeile: ab 10.6s
    a_line = fade(t, 10.6, 0.8)
    base = draw_text(base, (W / 2, Y_LINE), LINE_1, f_line, a_line, anchor="ma")
    base = draw_text(base, (W / 2, Y_LINE + 78), LINE_2, f_line, a_line, anchor="ma")

    return np.asarray(base.convert("RGB"))

# ---------------------------------------------------------------- Rendern
def main():
    here = os.path.dirname(os.path.abspath(__file__))
    silent_mp4 = os.path.join(here, "_video_only.mp4")
    final_mp4 = os.path.join(here, "someday-day-one.mp4")
    cover = os.path.join(here, "cover.jpg")
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()

    # Cover = Frame aus Sekunde 2 (SOMEDAY steht voll)
    Image.fromarray(render_frame(2.0)).save(cover, quality=92)

    writer = imageio.get_writer(
        silent_mp4, fps=FPS, codec="libx264", quality=9,
        macro_block_size=None, ffmpeg_params=["-pix_fmt", "yuv420p"],
    )
    for i in range(N_FRAMES):
        writer.append_data(render_frame(i / FPS))
    writer.close()

    # Stumme Tonspur anhaengen (Instagram/TikTok-freundlich)
    subprocess.run([
        ffmpeg, "-y", "-i", silent_mp4,
        "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100",
        "-shortest", "-c:v", "copy", "-c:a", "aac", "-b:a", "128k",
        final_mp4,
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    os.remove(silent_mp4)

    print("fertig:", final_mp4)
    print("cover :", cover)


if __name__ == "__main__":
    main()
