# Prompt-Pack — DER MORGEN (AI-Bilder)

11 Bilder: Hook (top+bottom), Slides 2-5 (je top+bottom), CTA (1).
Alle im Hochformat 4:5. Ziel: DIESELBE Person auf allen Bildern.

## So bleibt der Charakter konstant (WICHTIG)
- **Midjourney:** ein Referenzfoto von dir hochladen -> `--cref <URL>` an JEDEN
  Prompt, dazu fester `--seed 1234` und `--ar 4:5 --style raw`.
- **Higgsfield:** Charakter/"Soul" aus deinem Referenzbild anlegen, dann
  denselben Charakter für jeden Prompt wählen.
- Immer denselben STYLE- und CHARACTER-Block voranstellen, nur die Szene ändern.

## Bausteine (einmal anpassen, überall einsetzen)
**[[CHAR]]** = a man in his early 30s, lean athletic build, short dark hair,
short beard, [DEINE Merkmale/Outfit hier ersetzen]

**[[STYLE]]** = cinematic photography, moody natural light, shallow depth of
field, subtle film grain, muted color palette, photorealistic, 4:5 vertical

**Negativ (falls Tool es unterstützt):** cartoon, illustration, deformed hands,
extra fingers, text, watermark, logo, oversaturated

Oben-Regel: warmes/klares Licht, aufgeräumt, wach.
Unten-Regel: kaltes bläuliches Screen-Licht, unordentlich, träge.

---

## HOOK
- TOP:    [[STYLE]], [[CHAR]] standing at a window at sunrise, warm light on
         his face, calm and awake, back-lit
- BOTTOM: [[STYLE]], [[CHAR]] buried under a blanket in a dark room, only a
         phone screen glowing, messy bed

## Slide 2 — 05:00 · Der Wecker
- TOP:    [[STYLE]], [[CHAR]] sitting on the edge of the bed, feet on the floor,
         phone lying face-down on the nightstand, dark quiet room, determined
- BOTTOM: [[STYLE]], [[CHAR]] under the blanket, hand slapping the snooze button,
         bright phone screen lighting his face, cluttered nightstand

## Slide 3 — 05:30 · Bewegung
- TOP:    [[STYLE]], [[CHAR]] running on an empty cold street at dawn, breath
         visible in the air, focused, wide shot
- BOTTOM: [[STYLE]], [[CHAR]] still asleep, curtains shut, a clock on the wall
         showing 08:00, dim room

## Slide 4 — 06:15 · Der Kopf
- TOP:    [[STYLE]], [[CHAR]] journaling at a wooden table, a cup of coffee and
         an open book, warm morning light, calm
- BOTTOM: [[STYLE]], [[CHAR]] lying in bed scrolling his phone, groggy face,
         cold blue light, blanket half over him

## Slide 5 — 06:45 · Der Start
- TOP:    [[STYLE]], [[CHAR]] drinking a glass of water next to a prepared
         breakfast, clean bright kitchen, unhurried
- BOTTOM: [[STYLE]], [[CHAR]] rushing out the front door, energy drink in hand,
         jacket half on, chaotic hallway, clearly late

## CTA (ein Bild)
- [[STYLE]], [[CHAR]] seen from behind watching a calm sunrise over the city,
         quiet and still, contemplative

---

## Dateinamen für den Compositor
Speichere die generierten Bilder in `assets/` genau so:
```
hook_top   hook_bottom
s2_top     s2_bottom
s3_top     s3_bottom
s4_top     s4_bottom
s5_top     s5_bottom
cta
```
(.jpg oder .png). Dann `python3 build_morning.py` -> fertige Slides.
