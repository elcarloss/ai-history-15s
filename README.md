# ai-history-15s — «La caída de la escala»

Película corta (15 s) hecha con **onetake** (skill de motion films, `~/.claude/skills/onetake`).
Concepto A de la ronda de conceptos: *un punto cae por un eje de años y en cada hito se multiplica; la
cantidad es la historia*.

**Look:** `riso` (papel crema, tintas rosa y azul, titulares condensados) — elegido por nombre en la ronda
de conceptos, no por defecto. **Escenario:** una sola hoja de papel vista en vertical; la cámara es lo único
que se mueve. **Locución:** edge-tts `es-MX-JorgeNeural` +21 %, 34 palabras, subtítulos quemados.

## Archivos

| archivo | qué |
|---|---|
| `comp.html` | la composición: un canvas, todo función pura de `t` |
| `motion.js` | copia de `lib/motion.js` (la librería de movimientos) |
| `look.js` | generado por `look.py apply riso` (los ocho colores y tres caras, en línea) |
| `subs.js` | los subtítulos, escritos por `vo_es.py` |
| `vo/` | `lines.txt`, `vo.wav`, `words.json`, `subs.json`, `plan.json` |
| `vo_es.py` | la locución: edge-tts con límites de palabra → tiempos, subtítulos, montaje |
| `score.py` | el sonido: la paleta del skill + la voz, una sola sala |
| `beat-sheet.md` | la hoja de beats (concepto, look, números, tiempos) |
| `draft.mp4` | el corte de revisión: 1920×1080 · 30 fps |
| `film.mp4` | el final: 3840×2160 · 60 fps |

## Los números que muestra

| año | modelo | parámetros | fuente |
|---|---|---|---|
| 2012 | AlexNet | 60 M | público |
| 2018 | BERT | 340 M | público |
| 2020 | GPT-3 | 175 000 M | público |
| 2023 | GPT-4 | ≈1 800 000 M | estimado |
| 2026 | frontera | ≈3 000 000 M | estimado (Llama 4 Behemoth ~2 T; MAI-Base 2 ~2,8 T) |

Cierre: **60 M → ≈3 000 000 M = 50 000× en 14 años.**
El dato de 2023 y el de 2026 van marcados como *estimado* en pantalla; el Stanford HAI AI Index 2026
advierte que «parameter counts have stayed near 1 trillion for three years, though reporting from frontier
labs has stopped».

## La mecánica

- **La caída:** el punto acelera (`y = y₀ + 130·(t−1,4)²`) y la cámara lo sigue con un desfase de resorte
  (ζ .8, ω 9) mirando 0,1 s por delante — el chase del skill, no el follow.
- **El desgarro:** en cada hito el punto abre la tipografía del año (`impactSplit`): el «2012» se separa
  y, por el hueco, sube el dato (`maskRise`).
- **La multiplicación:** en cada desgarro el punto se parte en dos; los gemelos heredan su velocidad y
  caen con una aceleración algo menor, así que la estela se abre detrás (16 puntos al final).
- **El eje:** a la izquierda, los años que la cámara va dejando atrás (2013…2025), con su marca.
- **La ráfaga:** en el fondo del eje (8,60 s) el punto choca contra el «2026» y una retícula de ~7 000
  puntos se imprime desde el impacto hacia fuera — *la caja está llena de puntos*.
- **El cartel:** la retícula se congela, una banda limpia se abre en el medio y el remate cae:
  `60 M (2012) → ≈3 000 000 M (2026 · estimado)` / **50 000×** / EN 14 AÑOS.
- **La cámara:** abre a 0,70× durante la caída final (se ve el fondo del eje) y se lanza sobre el choque.

## El oráculo

`verify_promo.py draft.mp4 --comp comp.html --shots 0,1.4,3.05,4.3,5.7,6.9,8.6,9.6,15.0` → **PASS**

```
draft  1920×1080 · 30 fps          final  3840×2160 · 60 fps · AAC 48 kHz estéreo · 15,000 s
PASS  cadence    CV 0.84 (need >= 0.25)
PASS  rest       still 0.35  longest quiet 2.58 s
PASS  burst      bursts [(3.5, 3.83), (8.92, 10.17)]
PASS  not-flat   row-profile variation 0.71–0.80
PASS  audio      peak -4.5 dBFS  clipped 0  quiet 0.235
PASS  continuity carry score 1.00 over 1 boundaries
PASS  curves     peak 272 px/frame @60 fps, shutter 180° (render.json)
VERDICT: PASS
```

## Lo que se corrigió sobre la marcha

1. **El type salía en x=0.** El helper de texto dibujaba en el origen con `textAlign:center` → todo el
   type fuera de cuadro. Ahora el helper recibe x e y.
2. **El punto se salía de cuadro.** La cámara seguía `leadY` (con `ACC·t²`) y los puntos caían con
   `½·ACC·t²`: la mitad de velocidad. El punto quedaba dos veces más abajo de donde la cámara miraba.
3. **Los puntos salían NaN.** Las fichas usaban `y0` y la función leía `yb` → nada se dibujaba.
4. **La cámara nunca se paraba.** La predicción de 0,1 s seguía empujando después del choque: el cartel
   final no era quieto y el pie de quietud cayó a 0,089. Ahora la velocidad es 0 en cuanto el punto se posa.
5. **El cartel tapaba su propia línea.** La banda limpia y las tres líneas del remate no cuadraban con la
   posición real de la cámara: la banda subió a `[120, 560]` (px de mundo sobre YB) y el remate se repartió
   en 180 / 380 / 500.
5. **El tramo de caída salía vacío.** Se añadió el eje de años (el «suelo de años» del concepto) y la
   estela de puntos; la cámara abre a 0,70× y se lanza sobre el impacto.
6. **El «2026» se recompacía** tras el desgarro (la ventana de cierre de `impactSplit`): para ese hito
   la ventana de cierre nunca llega, así que el año se queda abierto.
7. **El campo salía como anillos** (un radar) en vez de caja llena: ahora es una retícula impresa que
   nace del impacto.

## Licencia

El skill onetake es **PolyForm Noncommercial 1.0.0**: uso no comercial. La música no se usó (sin pista
con licencia verificada al lado del corte): el sonido es paleta sintética + voz, todo original.
