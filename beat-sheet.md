# ai-history-15s — hoja de beats

**Concepto (elegido en la ronda de conceptos de la sesión del 24 nov):** *A · La caída de la escala*.
Un punto cae por un eje de años (2012 → 2026) y en cada hito se multiplica; la cantidad **es** la historia.
Un elemento que se transforma, una sola toma, ningún corte.

**Look (elegido por nombre, no por defecto):** `riso` — papel crema, tintas fluorescentes rosa y azul,
titulares condensados. Materia impresa: la película es un cartel que se llena de puntos.

**Stage:** una sola hoja de papel crema vista en vertical; la cámara baja por ella. Todo el mundo
(type, reglas, puntos) vive en coordenadas de mundo; la cámara es la única que se mueve.

**Grammar de cámara:** una sola toma continua; la cámara persigue al punto con un *lag* de resorte
(chase, no follow) mirando 0,1 s por delante, se frena en cada hito para encuadrarlo, **abre a 0,70×**
en la caída final (se ve el fondo del eje) y **se lanza sobre el choque** (0,70 → 1,0 en 0,45 s).

**Transiciones:** desgarro del año (el punto abre la tipografía) + el remate en el cartel.

## Números que la película muestra (todos en *millones de parámetros*)

| año | modelo | valor | nota |
|---|---|---|---|
| 2012 | AlexNet | 60 M | público |
| 2018 | BERT | 340 M | público |
| 2020 | GPT-3 | 175 000 M | público |
| 2023 | GPT-4 | ≈1 800 000 M | estimado |
| 2026 | frontera | ≈3 000 000 M | estimado (Llama 4 Behemoth ~2 T, MAI-Base 2 ~2,8 T) |

Cierre: **60 M → ≈3 000 000 M = 50 000× en 14 años.**

Fuentes del dato de frontera: Stanford HAI AI Index 2026 («parameter counts have stayed near 1 trillion for
three years, though reporting from frontier labs has stopped»), Llama 4 Behemoth (~2 T), Microsoft MAI-Base 2
(~2,8 T). Los dos últimos valores van marcados como *estimado* en pantalla y en la locución.

## Narration (es-MX-JorgeNeural, 35 palabras)

| línea | texto | dónde cae |
|---|---|---|
| L1 | En 2012, una red neuronal tenía sesenta millones de parámetros. | 0.64–4.58 · el desgarro de 2012 (3.05) cae en «sesenta millones» |
| L2 | En 2020, ciento setenta mil millones. | 4.98–7.58 · el desgarro de 2020 (5.70) cae en «ciento setenta mil» |
| L3 | Hoy, billones. | 7.98–9.25 · el impacto en el fondo (8.60) cae en «billones» |
| L4 | La historia de la IA no es una lista de años: | 9.65–11.95 · sobre la ráfaga y el cartel ya Frozen |
| L5 | es una caída que multiplica. | 12.35–13.86 · sobre el cartel |

Voz: edge-tts `es-MX-JorgeNeural` a +21 % (2,88 palabras/s, la prosa de un documental). Los
tiempos van sobre las palabras que nombran el dato.

## Beat sheet

| t | beat | largo | qué se mueve | qué está quieto | qué sobrevive al corte |
|---|---|---|---|---|---|
| 0.00–1.40 | **masthead**: el cartel, un solo punto azul arriba | 1.40 s | el título aterriza (0.30–0.90) | el punto, el papel | — |
| 1.40–3.05 | el punto cae; la cámara baja detrás de él | 1.65 s | el punto, la cámara | el papel | el punto |
| 3.05 | **desgarro 2012** · AlexNet · 60 M | golpe | el año se abre por el punto; el punto se parte en 2 | el resto del papel | el punto + el año desgarrado |
| 3.05–4.30 | caída | 1.25 s | la cámara | | el punto |
| 4.30 | **desgarro 2018** · BERT · 340 M | golpe | idem → 4 puntos | | idem |
| 4.30–5.70 | caída | 1.40 s | la cámara | | |
| 5.70 | **desgarro 2020** · GPT-3 · 175 000 M | golpe | idem → 8 puntos | | |
| 5.70–6.90 | caída | 1.20 s | la cámara | | |
| 6.90 | **desgarro 2023** · GPT-4 · ≈1 800 000 M | golpe | idem → 16 puntos | | |
| 6.90–8.60 | **la caída**: los años pasan volando, la estela se abre, la cámara abre el plano | 1.70 s | la cámara acelera y retrocede; los años del eje se deslizan | | los 16 puntos |
| 8.60 | **el fondo del eje**: el punto choca contra 2026 y abre la retícula | golpe | la ráfaga (≈7 000 puntos) | | el campo de puntos |
| 8.60–9.60 | **la ráfaga**: la retícula impresa llena el cuadro desde el impacto | 1.00 s | la rejilla de puntos que se imprime hacia fuera | | |
| 9.60–15.00 | **el cartel**: el campo congelado, una banda limpia, el remate | 5.40 s | solo la tipografía (10.15 y 12.18) | el campo de puntos | el campo |

La banda limpia (world YB+180 … YB+520) es donde se posa el cartel: 60 M (2012) → ≈3 000 000 M
(2026 · estimado) / **50 000×** / EN 14 AÑOS. El «2026» desgarrado queda arriba, con el punto
azul clavado en el medio: es el emblema del cartel.

Sin cortes: una sola toma. El *carry* es el punto que cae y el campo que queda.

## Ritmo que se busca

- longing de plano: 0.90 s … 5.40 s (×6) — CV medido 0.84 ✓ (leg: ≥ 0.25)
- quietud: el cartel congelado (9.60–15.00) + la apertura → medido 0,35 de frames quietos y un tramo
  quieto de 2,58 s ✓ (leg: ≥ 25 % y ≥ 1 s)
- ráfaga: la retícula que se imprime (8.60–9.60) ✓
- plano de filas: la caída acelera y el remate congela → perfil muy variable ✓
- curvas: el pico medido por probe.py es 150 px/frame (la cámara recupera el desfase en cada
  desgarro) — se renderiza con obturador de 180°, así que la leg pasa con blur ✓
- continuidad: probe.py da 1,00 — una sola toma, cero fronteras de reemplazo ✓

## Sonido

- Una sola sala (IR sintética, T60 1,1 s). Materiales de la paleta: `glass`, `sub`, `bubble`, `air`.
- Un sonido por hito (glass = el desgarro, sub = el golpe, bubble = el punto que se parte), un `air` en cada
  aceleración de la caída, un `sub` + `air` en el fondo del eje, un `sub` al posarse el cartel.
- **Sin cama continua**: el silencio entre líneas es el que da el tramo quieto al pie de audio
  (≥ 15 % de frames bajo −40 dBFS).
- Locución es-MX-JorgeNeural en primer plano; los eventos se mezclan por debajo.
- Nada de música de fondo: no hay pista con licencia verificada al lado del corte.
