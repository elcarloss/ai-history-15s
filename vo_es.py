#!/usr/bin/env python3
"""vo_es.py — la locución de «ai-history-15s»: edge-tts (es-MX-JorgeNeural) con límites de palabra.

Escribe:
  vo/vo.wav      — la locución montada en la línea de tiempo (48 kHz mono)
  vo/words.json  — palabra → [inicio, fin] en tiempo de película
  vo/subs.json   — los subtítulos: trozos de ≤42 caracteres, con sus tiempos
  vo/plan.json   — dónde empieza cada línea
  subs.js        — lo mismo que subs.json, para la composición (window.__SUBS)

Corre con el venv que tiene edge-tts:  ~/.venvs/a2e/bin/python vo_es.py
"""
import asyncio, json, os, re, subprocess, sys, wave

import numpy as np

SR = 48000
VOICE = os.environ.get("VOICE", "es-MX-JorgeNeural")
RATE = os.environ.get("RATE", "+0%")
LEAD = float(os.environ.get("LEAD", "0.35"))       # silencio antes de la primera línea
BREATH = float(os.environ.get("BREATH", "0.42"))   # silencio entre líneas
HERE = os.path.dirname(os.path.abspath(__file__))
VO = os.path.join(HERE, "vo")
LINES = os.path.join(VO, "lines.txt")


def decode(mp3_bytes, path):
    """edge-tts devuelve mp3: a wav 48 kHz mono."""
    raw = os.path.join(VO, "_tmp.mp3")
    open(raw, "wb").write(mp3_bytes)
    wav = path
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-ac", "1", "-ar", str(SR), wav], check=True)
    os.remove(raw)
    x = np.frombuffer(open(wav, "rb").read()[44:], dtype=np.int16).astype(np.float32) / 32767
    return x


def write_wav(path, x):
    pcm = (np.clip(x, -1, 1) * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())


def trim_lead(x, thr=0.004):
    """Quita el silencio inicial; devuelve (x, segundos_quitados)."""
    idx = np.where(np.abs(x) > thr)[0]
    if len(idx) == 0:
        return x, 0.0
    a = max(0, idx[0] - int(0.02 * SR))
    return x[a:], a / SR


def trim_tail(x, thr=0.004, keep=0.10):
    """Quita el silencio final (edge-tts deja ~1,2 s tras cada punto)."""
    idx = np.where(np.abs(x) > thr)[0]
    if len(idx) == 0:
        return x
    b = min(len(x), idx[-1] + int(keep * SR))
    return x[:b]


async def synth(text):
    """Síntesis con límites de palabra. El texto va al endpoint de Microsoft."""
    import edge_tts
    for attempt in range(1, 5):
        try:
            audio = bytearray(); words = []
            comm = edge_tts.Communicate(text, VOICE, rate=RATE, boundary="WordBoundary")
            async for ch in comm.stream():
                if ch["type"] == "audio":
                    audio += ch["data"]
                elif ch["type"] == "WordBoundary":
                    words.append({"t": ch["offset"] / 1e7, "d": ch["duration"] / 1e7, "text": ch["text"]})
            if audio:
                return bytes(audio), words
            why = "el endpoint devolvió audio vacío"
        except Exception as e:
            why = f"{type(e).__name__}: {e}"
        print(f"  ⚠ edge-tts intento {attempt} falló ({why}); reintento")
        await asyncio.sleep(1.5 * attempt)
    raise SystemExit(f"edge-tts no pudo sintetizar: {text[:40]!r}")


def clauses(line):
    parts = re.findall(r"[^,.?!;:]+[,.?!;:]*\s*", line)
    return [p.strip() for p in parts if p.strip()] or [line]


def chunks(line, mx=42):
    """Trozos de subtítulo: las cláusulas se pegan mientras quepan en mx caracteres."""
    out = []
    for p in clauses(line):
        if out and not re.search(r"[.?!]$", out[-1][0]) and len(out[-1][0]) + 1 + len(p) <= mx:
            out[-1] = (out[-1][0] + " " + p, out[-1][1])
        else:
            out.append((p, 1))
    return out


async def main():
    lines = [l.strip() for l in open(LINES, encoding="utf-8") if l.strip()]
    segs, allwords = [], []
    for i, line in enumerate(lines, 1):
        audio, words = await synth(line)
        path = os.path.join(VO, f"t{i}.wav")
        x = decode(audio, path)
        x, cut = trim_lead(x)
        x = trim_tail(x)
        write_wav(path, x)
        # los límites de palabra, corregidos por el silencio que se quitó
        for w in words:
            w["t"] -= cut
        segs.append((x, words))
        print(f"  línea {i}: {len(x)/SR:.2f} s · {len(words)} palabras · «{line[:44]}»")

    # la línea de tiempo:Lead + líneas separadas por un respiro
    starts, t = [], LEAD
    for x, _ in segs:
        starts.append(round(t, 3))
        t += len(x) / SR + BREATH
    total = round(t - BREATH, 3)

    words_out, subs = {}, []
    for i, (x, words) in enumerate(segs):
        t0 = starts[i]
        ws = []
        for w in words:
            s = t0 + max(0.0, w["t"]); e = s + w["d"]
            ws.append([w["text"], round(s, 3), round(e, 3)])
        words_out[str(i + 1)] = ws
        # los trozos de subtítulo, contados por palabras
        idx = 0
        cs = chunks(lines[i])
        for j, (c, _) in enumerate(cs):
            n = len(c.split())
            start_w = ws[idx] if idx < len(ws) else None
            if start_w is None:
                break
            idx += n
            if j + 1 < len(cs):
                nxt = ws[idx] if idx < len(ws) else None
                e = (nxt[1] if nxt else start_w[2]) + t0
            else:
                e = t0 + len(x) / SR
            s = start_w[1] - 0.05
            subs.append([round(s, 2), round(e, 2), c])

    # la locución montada
    out = np.zeros(int((total + 0.2) * SR), dtype=np.float32)
    for i, (x, _) in enumerate(segs):
        a = int(starts[i] * SR)
        out[a:a + len(x)] = x
    write_wav(os.path.join(VO, "vo.wav"), out)

    json.dump(words_out, open(os.path.join(VO, "words.json"), "w"), ensure_ascii=False)
    json.dump(subs, open(os.path.join(VO, "subs.json"), "w"), ensure_ascii=False)
    json.dump({"VO": starts, "durs": [round(len(x) / SR, 3) for x, _ in segs], "end": total, "voice": VOICE, "rate": RATE},
              open(os.path.join(VO, "plan.json"), "w"), ensure_ascii=False)
    js = "/* subs.js — generado por vo_es.py · window.__SUBS = [[t0, t1, texto], …] */\nwindow.__SUBS = " + \
        json.dumps(subs, ensure_ascii=False) + ";\n"
    open(os.path.join(HERE, "subs.js"), "w", encoding="utf-8").write(js)

    print(f"\n  voz {VOICE} {RATE} · {len(lines)} líneas · {total:.2f} s de película")
    print(f"  subtítulos: {len(subs)} trozos")
    for q in subs:
        print(f"   {q[0]:6.2f} {q[1]:6.2f}  {q[2]}")


if __name__ == "__main__":
    asyncio.run(main())
