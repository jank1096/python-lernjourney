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
WATERMARK = "@yourhandle"
WATERMARK_ALPHA = 96       # dezent, durchgehend

FONT_MAIN = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SIZE_MAIN = 160
SIZE_LINE = 60
SIZE_MARK = 34

f_main = ImageFont.truetype(FONT_MAIN, SIZE_MAIN)
f_line = ImageFont.truetype(FONT_MAIN, SIZE_LINE)
f_mark = ImageFont.truetype(FONT_MAIN, SIZE_MARK)

# ---------------------------------------------------------------- Wortlayout
# SOMEDAY = SOME + DAY (bold, additiv -> pixelgenau). DAY behaelt seine
# Home-Position, egal ob SOME sichtbar ist.
def width(txt, font):
    return font.getlength(txt)

w_some = width("SOME", f_main)
w_day = width("DAY", f_main)
w_one = width("ONE", f_main)
w_space = width(" ", f_main)
w_someday = w_some + w_day

Y_MAIN = 760                                   # Oberkante der Hauptwoerter
x_someday = (W - w_someday) / 2                # SOMEDAY zentriert
x_some = x_someday
x_day_home = x_someday + w_some                # <- DAY bleibt hier stehen

# Zielbild "DAY ONE", horizontal zentriert
w_dayone = w_day + w_space + w_one
x_day_target = (W - w_dayone) / 2
x_one_target = x_day_target + w_day + w_space

Y_LINE = 1180                                  # Schlusszeile (2-zeilig)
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
    base = draw_text(base, (x_some, Y_MAIN), "SOME", f_main, a_some)

    # --- DAY: erscheint 0.4s, bleibt bis 5.4 an Home-Position, gleitet dann
    a_day = fade(t, 0.4, 0.6)
    if t < 5.4:
        x_day = x_day_home
    else:
        p = smoothstep((t - 5.4) / 1.0)        # 1s Gleiten, ease-in-out
        x_day = x_day_home + (x_day_target - x_day_home) * p
    base = draw_text(base, (x_day, Y_MAIN), "DAY", f_main, a_day)

    # --- ONE: blendet waehrend des Gleitens dazu (ab 5.9s)
    a_one = fade(t, 5.9, 0.8)
    base = draw_text(base, (x_one_target, Y_MAIN), "ONE", f_main, a_one)

    # --- Schlusszeile: ab 10.6s
    a_line = fade(t, 10.6, 0.8)
    base = draw_text(base, (W / 2, Y_LINE), LINE_1, f_line, a_line, anchor="ma")
    base = draw_text(base, (W / 2, Y_LINE + 86), LINE_2, f_line, a_line, anchor="ma")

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
