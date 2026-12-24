"""Moteur des vidéos de live coding : rend une suite de scènes (éditeur, terminal,
diapositives) en MP4 1920x1080, avec sous-titres incrustés et fichier .srt.

Une scène est un dict ; voir ex1_cesar.py pour un exemple complet. Usage :
    python ex1_cesar.py            -> videos/live_coding_ex1_cesar.mp4 + .srt + script .md
"""

import subprocess
import wave
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from pygments.lexers import PythonLexer
from pygments.token import Comment, Keyword, Name, Number, Operator, String, Token

ICI = Path(__file__).resolve().parent
FONTS = ICI.parents[1] / "05_poster" / "assets" / "fonts"
W, H, FPS, HZ = 1920, 1080, 30, 48000

# Charte du projet (mêmes valeurs que build_pptx.py)
NAVY, NAVY_2, LIGHT, TEAL, GRAY, WHITE = "#0B132B", "#1C2541", "#F4F6F8", "#5BC0BE", "#6B7A8F", "#FFFFFF"
ED_BG, ED_TAB, ED_GUTTER, ED_FOCUS, ED_TEXT = "#1E1E2E", "#181825", "#6C7086", "#313450", "#CDD6F4"
OK, KO, WARN = "#A6E3A1", "#F38BA8", "#F9E2AF"


def font(name, size):
    return ImageFont.truetype(str(FONTS / f"{name}.ttf"), size)


F_TITLE = font("Roboto-700", 34)
F_STEP = font("Roboto-500", 26)
F_PANEL_T = font("Roboto-700", 32)
F_PANEL = font("Roboto-400", 27)
F_PANEL_M = font("RobotoMono-500", 24)
F_SUB = font("Roboto-500", 32)
F_CODE = font("RobotoMono-400", 24)
F_TAB = font("Roboto-400", 22)
F_BIG = font("Roboto-900", 72)
F_MED = font("Roboto-400", 36)

CODE_X0, CODE_Y0, CODE_W, CODE_H = 40, 110, 1250, 790
PANEL_X0, PANEL_W = 1320, 560
LINE_H = 35
MAX_LINES = (CODE_H - 60) // LINE_H
MAX_TERM = (CODE_H - 70) // (LINE_H - 2)
MAX_COLS, TERM_COLS = 80, 84  # colonnes visibles dans l'éditeur et dans le terminal

COLORS = [
    (String.Doc, "#94E2D5"), (String, OK), (Comment, ED_GUTTER), (Keyword.Constant, "#FAB387"),
    (Keyword, "#CBA6F7"), (Name.Function, "#89B4FA"), (Name.Builtin, WARN), (Number, "#FAB387"),
    (Operator, "#89DCEB"),
]


def tok_color(ttype):
    for t, c in COLORS:
        if ttype in t:
            return c
    return ED_TEXT


def highlight(text):
    """Texte -> liste de lignes, chaque ligne = liste de (couleur, morceau)."""
    lines = [[]]
    for ttype, val in PythonLexer(stripnl=False, ensurenl=False).get_tokens(text):
        parts = val.split("\n")
        for i, p in enumerate(parts):
            if i:
                lines.append([])
            if p:
                lines[-1].append((tok_color(ttype), p))
    return lines


def wrap(draw, text, fnt, width):
    out = []
    for signe in ("»", ":", ";", "?", "!"):  # espaces insécables de la typographie française
        text = text.replace(f" {signe}", f"\u00a0{signe}")
    text = text.replace("« ", "«\u00a0")
    for para in text.split("\n"):
        line = ""
        for word in para.split(" "):
            test = f"{line} {word}".strip()
            if draw.textlength(test, font=fnt) <= width:
                line = test
            else:
                out.append(line)
                line = word
        out.append(line)
    return out


# --------------------------------------------------------------------------- rendu

def draw_header(d, title, step):
    d.rectangle([0, 0, W, 90], fill=NAVY)
    d.rectangle([0, 86, W, 90], fill=TEAL)
    d.text((40, 45), title, font=F_TITLE, fill=WHITE, anchor="lm")
    if step:
        d.text((W - 40, 45), step, font=F_STEP, fill=TEAL, anchor="rm")


def draw_subtitle(d, text):
    if not text:
        return
    lines = wrap(d, text, F_SUB, 1640)
    h = 46 * len(lines) + 30
    y0 = 1060 - h
    d.rounded_rectangle([100, y0, W - 100, 1060], radius=16, fill=NAVY_2)
    for i, ln in enumerate(lines):
        d.text((W // 2, y0 + 15 + 23 + 46 * i), ln, font=F_SUB, fill=WHITE, anchor="mm")


def draw_panel(d, panel):
    if not panel:
        return
    d.rounded_rectangle([PANEL_X0, CODE_Y0, PANEL_X0 + PANEL_W, CODE_Y0 + CODE_H], radius=14, fill=WHITE)
    d.rectangle([PANEL_X0, CODE_Y0, PANEL_X0 + 8, CODE_Y0 + CODE_H], fill=TEAL)
    title, items = panel
    y = CODE_Y0 + 30
    for ln in wrap(d, title, F_PANEL_T, PANEL_W - 60):
        d.text((PANEL_X0 + 35, y), ln, font=F_PANEL_T, fill=NAVY)
        y += 42
    y += 14
    for item in items:
        if item.startswith("`"):  # ligne de code
            for ln in item.strip("`").split("\n"):
                d.text((PANEL_X0 + 40, y), ln, font=F_PANEL_M, fill="#1C6E6C")
                y += 34
            y += 10
            continue
        lines = wrap(d, item, F_PANEL, PANEL_W - 95)
        d.ellipse([PANEL_X0 + 38, y + 13, PANEL_X0 + 48, y + 23], fill=TEAL)
        for ln in lines:
            d.text((PANEL_X0 + 62, y), ln, font=F_PANEL, fill="#22304A")
            y += 37
        y += 12


def draw_window(d, label):
    d.rounded_rectangle([CODE_X0, CODE_Y0, CODE_X0 + CODE_W, CODE_Y0 + CODE_H], radius=14, fill=ED_BG)
    d.rounded_rectangle([CODE_X0, CODE_Y0, CODE_X0 + CODE_W, CODE_Y0 + 46], radius=14, fill=ED_TAB)
    d.rectangle([CODE_X0, CODE_Y0 + 30, CODE_X0 + CODE_W, CODE_Y0 + 46], fill=ED_TAB)
    for i, c in enumerate(["#F38BA8", "#F9E2AF", "#A6E3A1"]):
        d.ellipse([CODE_X0 + 20 + 26 * i, CODE_Y0 + 16, CODE_X0 + 34 + 26 * i, CODE_Y0 + 30], fill=c)
    d.text((CODE_X0 + 110, CODE_Y0 + 23), label, font=F_TAB, fill="#A6ADC8", anchor="lm")


def draw_editor(d, st):
    text, cur, top = st["text"], st["cursor"], st["top"]
    draw_window(d, st["file"])
    lines = highlight(text)
    cur_line = text[:cur].count("\n")
    cur_col = cur - (text.rfind("\n", 0, cur) + 1)
    cw = d.textlength("M", font=F_CODE)
    x_code = CODE_X0 + 86
    for row in range(MAX_LINES):
        i = top + row
        if i >= len(lines):
            break
        y = CODE_Y0 + 62 + row * LINE_H
        raw = "".join(p for _, p in lines[i])
        if any(f in raw for f in st["focus"]) and raw.strip():
            d.rectangle([CODE_X0 + 80, y - 3, CODE_X0 + CODE_W - 10, y + LINE_H - 5], fill=ED_FOCUS)
        d.text((CODE_X0 + 70, y), str(i + 1), font=F_CODE, fill=ED_GUTTER, anchor="ra")
        x = x_code
        reste = MAX_COLS
        for color, part in lines[i]:
            if len(raw) > MAX_COLS and len(part) >= reste:  # ligne trop longue : coupée, avec un repère
                part = part[:reste - 1] + "…" if reste else ""
            reste -= len(part)
            part = part.replace("ᵢ", "i")  # absent de Roboto Mono
            d.text((x, y), part, font=F_CODE, fill=color)
            x += cw * len(part)
        if i == cur_line and st["blink"]:
            cx = x_code + cw * cur_col
            d.rectangle([cx, y - 1, cx + 3, y + LINE_H - 7], fill="#F5E0DC")


def draw_terminal(d, st):
    draw_window(d, "Terminal")
    y = CODE_Y0 + 66
    for ln in st["lines"][-MAX_TERM:]:  # défile comme un vrai terminal
        x = CODE_X0 + 30
        for color, part in ln:
            d.text((x, y), part, font=F_CODE, fill=color)
            x += d.textlength(part, font=F_CODE)
        y += LINE_H - 2
    if st["blink"]:
        x = CODE_X0 + 30 + d.textlength("".join(p for _, p in st["lines"][-1]), font=F_CODE)
        d.rectangle([x + 2, y - LINE_H + 1, x + 14, y - 8], fill="#F5E0DC")


def draw_slide(d, sl):
    d.rectangle([0, 0, W, H], fill=NAVY)
    d.rectangle([0, H - 12, W, H], fill=TEAL)
    y = 300 if not sl.get("rows") else 140
    for ln in sl.get("kicker", "").split("\n"):
        if ln:
            d.text((W // 2, y), ln, font=F_STEP, fill=TEAL, anchor="mm")
            y += 50
    y += 40
    for ln in sl["title"].split("\n"):
        d.text((W // 2, y), ln, font=F_BIG, fill=WHITE, anchor="mm")
        y += 90
    y += 20
    for ln in sl.get("subtitle", "").split("\n"):
        if ln:
            d.text((W // 2, y), ln, font=F_MED, fill="#C9D3E0", anchor="mm")
            y += 52
    rows = sl.get("rows")
    if rows:
        y += 10
        for a, b in rows:
            d.rounded_rectangle([170, y, W - 170, y + 62], radius=10, fill=NAVY_2)
            d.text((200, y + 31), a, font=F_PANEL_M, fill=OK, anchor="lm")
            d.text((860, y + 31), b, font=F_PANEL, fill=WHITE, anchor="lm")
            y += 74


def render(state):
    img = Image.new("RGB", (W, H), LIGHT)
    d = ImageDraw.Draw(img)
    if state["kind"] == "slide":
        draw_slide(d, state["slide"])
    else:
        draw_header(d, state["title"], state["step"])
        (draw_editor if state["kind"] == "editor" else draw_terminal)(d, state)
        draw_panel(d, state["panel"])
    draw_subtitle(d, state["sub"])
    return img.tobytes()


# --------------------------------------------------------------------------- timeline

def cap_duration(text):
    return max(2.6, len(text) / 15 + 0.8)  # ~15 caractères/s : vitesse de lecture confortable


def edit_frames(old, new, t0):
    """Liste de (temps, texte, curseur) passant de old à new : effacement puis frappe."""
    p = 0
    while p < min(len(old), len(new)) and old[p] == new[p]:
        p += 1
    s = 0
    while s < min(len(old), len(new)) - p and old[-1 - s] == new[-1 - s]:
        s += 1
    # Insertion pure : on la cale en début de ligne, là où on taperait vraiment.
    while len(old) == p + s and p and old[p - 1] != "\n" and new[p - 1] == new[len(new) - s - 1]:
        p, s = p - 1, s + 1
    tail = old[len(old) - s:] if s else ""
    mid_old, mid_new = old[p:len(old) - s], new[p:len(new) - s]
    out, t = [], t0
    for k in range(len(mid_old), -1, -1):  # retour arrière
        out.append((t, old[:p] + mid_old[:k] + tail, p + k))
        t += 1 / 30
    if not mid_old:  # insertion : on ouvre d'abord les lignes vides, puis on tape dedans
        corps = mid_new.rstrip("\n")
        tail, mid_new = mid_new[len(corps):] + tail, corps
    for k in range(1, len(mid_new) + 1):  # frappe ; indentation et lignes vides plus rapides
        ch = mid_new[k - 1]
        t += 0.02 if ch in " \n" else 1 / 15
        out.append((t, new[:p] + mid_new[:k] + tail, p + k))
    return out, t


def lire_wav(chemin):
    with wave.open(str(chemin)) as w:
        assert (w.getnchannels(), w.getsampwidth(), w.getframerate()) == (1, 2, HZ), f"{chemin} : WAV mono 16 bits 48 kHz attendu"
        return w.readframes(w.getnframes())


def build(scenes, title, out_mp4, voix=None):
    """Calcule la timeline puis envoie les images à ffmpeg ; écrit aussi le .srt.

    voix : dossier contenant 01.wav, 02.wav... (un par sous-titre) ; l'image se cale alors sur la voix.
    """
    clips = []
    if voix:
        n = sum(len(sc.get("captions", [])) for sc in scenes)
        clips = [lire_wav(Path(voix) / f"{i:02d}.wav") for i in range(1, n + 1)]
    durees = iter([len(c) / 2 / HZ + 0.45 for c in clips])
    timeline = []  # (t_debut, t_fin, fonction_etat(t))
    subs = []
    t = 0.0
    editor = {"text": "", "cursor": 0, "top": 0, "file": ""}
    for n, sc in enumerate(scenes):
        caps = sc.get("captions", [])
        cap_times, tc = [], t
        for c in caps:
            dt = next(durees) if voix else cap_duration(c)
            cap_times.append((tc, tc + dt, c))
            tc += dt
        common = dict(title=title, step=sc.get("step", ""), panel=sc.get("panel"))
        start = t
        if sc["kind"] == "editor":
            if "file" in sc:
                editor["file"] = sc["file"]
            if "text" in sc:
                editor.update(text=sc["text"], cursor=sc.get("cursor", 0))
            before = (editor["text"], editor["cursor"])
            frames, te = [], t + sc.get("delay", 0.8)
            for new in sc.get("edits", []):
                f, te = edit_frames(editor["text"], new, te)
                frames += f
                editor["text"], editor["cursor"] = new, f[-1][2]
                te += 0.6
            end = max(tc, te + 1.2, t + sc.get("min", 0))
            snap = dict(editor, focus=sc.get("focus", []), top_hint=sc.get("top", 40), kind="editor", **common)
            init = before
            timeline.append((start, end, snap, frames, init))
        elif sc["kind"] == "terminal":
            cmd_t0 = t + 0.6
            prompt = [(TEAL, "ws $ ")]
            typed = [(cmd_t0 + i / 14, i + 1) for i in range(len(sc["cmd"]))]
            out_t0 = cmd_t0 + len(sc["cmd"]) / 14 + 0.5
            end = max(tc, out_t0 + 0.06 * len(sc["output"]) + 2.5, t + sc.get("min", 0))
            timeline.append((start, end, dict(kind="terminal", prompt=prompt, cmd=sc["cmd"], typed=typed,
                                              out_t0=out_t0, output=sc["output"], **common), None, None))
        else:
            end = max(tc, t + sc.get("min", 4))
            timeline.append((start, end, dict(kind="slide", slide=sc["slide"], **common), None, None))
        subs += cap_times
        t = end

    total = t
    audio_in, audio_out = [], []
    if voix:
        piste = bytearray(int(total * HZ + HZ) * 2)
        for (a, _, _), clip in zip(subs, clips):
            i = int((a + 0.15) * HZ) * 2
            piste[i:i + len(clip)] = clip
        piste_wav = out_mp4.with_suffix(".tmp.wav")
        with wave.open(str(piste_wav), "wb") as w:
            w.setnchannels(1), w.setsampwidth(2), w.setframerate(HZ)
            w.writeframes(piste)
        audio_in, audio_out = ["-i", str(piste_wav)], ["-c:a", "aac", "-b:a", "160k", "-shortest"]
    proc = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
         "-r", str(FPS), "-i", "-", *audio_in, "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
         "-pix_fmt", "yuv420p", "-movflags", "+faststart", *audio_out, str(out_mp4)],
        stdin=subprocess.PIPE)
    cache_key, cache_img = None, None
    seg = 0
    for fi in range(int(total * FPS) + 1):
        now = fi / FPS
        while seg < len(timeline) - 1 and now >= timeline[seg][1]:
            seg += 1
        start, end, base, frames, init = timeline[seg]
        sub = next((c for a, b, c in subs if a <= now < b), "")
        blink = int(now * 2) % 2 == 0
        st = dict(base, sub=sub, blink=blink)
        if base["kind"] == "editor":
            if frames:
                cur = [f for f in frames if f[0] <= now]
                txt, pos = (cur[-1][1], cur[-1][2]) if cur else init
                typing = cur and cur[-1] is not frames[-1]
                st.update(text=txt, cursor=pos, blink=blink or typing)
            else:
                st.update(text=init[0], cursor=init[1])
            line = st["text"][:st["cursor"]].count("\n")
            st["top"] = max(0, min(base["top_hint"], line - 2), line - MAX_LINES + 3)
            key = (seg, st["text"], st["cursor"], st["blink"], sub)
        elif base["kind"] == "terminal":
            n_typed = sum(1 for tt, _ in base["typed"] if tt <= now)
            lines = [base["prompt"] + [(ED_TEXT, base["cmd"][:n_typed])]]
            n_out = 0 if now < base["out_t0"] else min(len(base["output"]), int((now - base["out_t0"]) / 0.06) + 1)
            lines += base["output"][:n_out]
            if n_out == len(base["output"]):
                lines.append(base["prompt"])
            st.update(lines=lines, blink=blink or n_typed < len(base["cmd"]))
            key = (seg, n_typed, n_out, st["blink"], sub)
        else:
            key = (seg, sub)
        if key != cache_key:
            cache_key, cache_img = key, render(st)
        proc.stdin.write(cache_img)
    proc.stdin.close()
    if proc.wait():
        raise RuntimeError("ffmpeg a échoué")
    if voix:
        piste_wav.unlink()

    def ts(x):
        ms = int(round(x * 1000))
        return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"

    srt = out_mp4.with_suffix(".srt")
    srt.write_text("\n".join(f"{i}\n{ts(a)} --> {ts(b)}\n{c}\n" for i, (a, b, c) in enumerate(subs, 1)),
                   encoding="utf-8")
    return total, subs


def color_check_line(line):
    """Colore une ligne de sortie de `fhe-cli check` comme dans un vrai terminal."""
    if line.startswith("  [ok]"):
        return [(OK, "  [ok]"), (ED_TEXT, line[6:])]
    if line.startswith("  [xx]"):
        return [(KO, "  [xx]"), (ED_TEXT, line[6:])]
    if line.startswith("  E "):
        return [(KO, line)]
    if "résolu." in line and "pas encore" not in line:
        return [(OK, line)]
    if "pas encore" in line or "à retirer" in line or line.startswith("Retirez"):
        return [(WARN, line)]
    return [(ED_TEXT, line)]
