#!/usr/bin/env python3
"""score.py — el sonido de «ai-history-15s»: la paleta del skill + la locución, una sola sala.

  python3 score.py   →  sfx.wav  (48 kHz estéreo, todo el mix)

Un sonido por hito, no uno por evento: el desgarro suena (glass), el punto que se parte (bubble),
la caída que se lanza (air), el choque contra el fondo (sub) y el cartel que se posa (sub).
La locución va en primer plano y los huecos entre líneas se quedan limpios: de ahí sale el
tramo quieto que pide el pie de audio.
"""
import os, sys, wave

import numpy as np

SKILL = os.path.expanduser("~/.claude/skills/onetake")
sys.path.insert(0, os.path.join(SKILL, "scripts"))
from sfx_palette import Score, air, glass, sub, bubble, pan_of

HERE = os.path.dirname(os.path.abspath(__file__))
DUR = 15.0

# la locución (vo/vo.wav) — la misma sala, casi sin envío
vo_path = os.path.join(HERE, "vo", "vo.wav")
w = wave.open(vo_path)
VO = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32767
VO = VO / (np.abs(VO).max() + 1e-9)
VO = np.repeat(VO[:, None], 2, axis=1).mean(axis=1)          # mono → el Score lo panea
w.close()

s = Score(dur=DUR, T60=1.1)
place = s.place

# ── la voz, primero ────────────────────────────────────────────────────────────────────────────────
place(VO, 0.0, gain=1.0, pan=0.0, send=0.05)

# ── los hitos: un glass (el desgarro) + un bubble (el punto que se parte) ───────────────────────────
# los tiempos son los de la composición (comp.html): 3.05 · 4.30 · 5.70 · 6.90 · 8.60
HITS = [(3.05, 587), (4.30, 659), (5.70, 784), (6.90, 880)]
for t, f in HITS:
    place(glass(f, 0.55, 0.7), t - 0.04, gain=0.17, pan=pan_of(960), send=0.30)
    place(bubble(520, 0.20), t + 0.06, gain=0.13, pan=pan_of(960), send=0.20)

# ── la caída final: el aire de la cámara ───────────────────────────────────────────────────────────
place(air(1.5, 180, 2400, 1.2, 0.55), 7.35, gain=0.20, pan=0.0, send=0.45, pan_to=0.25)

# ── el choque contra el fondo del eje: el sub y la multiplicación ──────────────────────────────────
place(sub(64, 0.9), 8.60, gain=0.42, pan=0.0, send=0.35)
place(air(1.2, 260, 3200, 1.3, 0.40), 8.66, gain=0.24, pan=0.0, send=0.50, pan_to=-0.2)
place(bubble(430, 0.26), 8.86, gain=0.12, pan=-0.25, send=0.25)
place(bubble(470, 0.24), 9.02, gain=0.11, pan=0.3, send=0.25)

# ── la retícula que se imprime ────────────────────────────────────────────────────────────────────
place(air(1.4, 1200, 300, 1.6, 0.45), 9.20, gain=0.14, pan=0.2, send=0.40, pan_to=-0.1)

# ── el cartel se posa ─────────────────────────────────────────────────────────────────────────────
place(sub(52, 1.1), 10.15, gain=0.30, pan=0.0, send=0.40)
# y nada más: el cierre es silencio (nada de acorde de stock)

s.write(os.path.join(HERE, "sfx.wav"), peak_db=-4.5)
