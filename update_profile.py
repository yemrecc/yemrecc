"""GitHub profil kartini (dark_mode.svg / light_mode.svg) uretir.

Icerigi degistirmek icin AYARLAR bolumunu duzenle, sonra calistir:
    python3 update_profile.py
Soldaki portre ascii_dark.txt ve ascii_light.txt dosyalarindan gelir.
"""
import sys
from pathlib import Path
from xml.sax.saxutils import escape

# ───────────────────────── AYARLAR ─────────────────────────
FULL_NAME = "Yunus Emre Coşkun"
TITLE = "yemrecc@github"

# ("Anahtar", "Deger")  -> bilgi satiri
# ("#", "Baslik")       -> bolum basligi
# None                  -> bos satir
LINES = [
    ("OS", "macOS"),
    ("Host", "Konya, Türkiye"),
    ("Kernel", "Computer Engineer, Web3 & AI Builder"),
    ("Education", "Konya Technical University"),
    None,
    ("Languages.Programming", "Python, TypeScript, Java"),
    ("Languages.Real", "Turkish, English"),
    ("Frameworks", "Vue.js, Nuxt, Flutter, Tailwind CSS"),
    None,
    ("Focus.AI", "Machine Learning, NLP, FreqAI"),
    ("Focus.Web3", "Smart Contracts, Algo Trading"),
    None,
    ("#", "Community"),
    ("Sepya.Network", "Web3 community, founder"),
    None,
    ("#", "Contact"),
    ("X", "@yemrecc"),
    ("LinkedIn", "yemrecc"),
    ("Telegram", "@yemrec"),
]

THEMES = {
    "dark": dict(bg="#161b22", text="#c9d1d9", key="#c084fc", value="#7dd3fc", dots="#616e7f"),
    "light": dict(bg="#f6f8fa", text="#24292f", key="#7c3aed", value="#0369a1", dots="#afb8c1"),
}
# ───────────────────────────────────────────────────────────

ROOT = Path(__file__).resolve().parent
WIDTH, COLS, CHAR, LINE, PAD = 985, 60, 9.6, 24, 18
ROW = 2.05  # portrede satir yuksekligi / karakter genisligi
INFO_X = WIDTH - PAD - COLS * CHAR
FONT = "CardMono, Menlo, 'DejaVu Sans Mono', 'Liberation Mono', monospace"


def heading(title):
    return [(title + " ", "text"), ("─" * (COLS - len(title) - 1), "dots")]


def field(key, value):
    dots = COLS - len(key) - len(value) - 5
    if dots < 1:
        sys.exit(f"Satir cok uzun, {1 - dots} karakter kisalt: {key}: {value}")
    return [(". ", "dots"), (key, "key"), (":", "text"), (" " + "." * dots + " ", "dots"), (value, "value")]


def build_rows():
    rows = [heading(TITLE)]
    for line in LINES:
        if line is None:
            rows.append([(".", "dots")])
        elif line[0] == "#":
            rows.append(heading("- " + line[1]))
        else:
            rows.append(field(*line))
    return rows


def text(x, y, content, char, attributes):
    """Metni sabit genislikte basar; hizalama ziyaretcinin fontundan etkilenmez."""
    body = content.lstrip(" ")
    x += (len(content) - len(body)) * char
    body = body.rstrip(" ")
    if not body:
        return ""
    length = f' textLength="{len(body) * char:.1f}"' if len(body) > 1 else ""
    safe = escape(body).replace(" ", "\u00a0")
    return f'<text x="{x:.1f}" y="{y:.1f}"{length} {attributes}>{safe}</text>'


def render(theme, rows, art):
    colors = THEMES[theme]
    height = len(rows) * LINE + 2 * PAD
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" '
        f'viewBox="0 0 {WIDTH} {height}" role="img" aria-label="{escape(FULL_NAME)} – GitHub">',
        "<style>@font-face{font-family:CardMono;src:local('Consolas');size-adjust:109%}"
        f"text{{font-family:{FONT};font-size:16px}}"
        + "".join(f".{name}{{fill:{colors[name]}}}" for name in ("text", "key", "value", "dots"))
        + "</style>",
        f'<rect width="{WIDTH}" height="{height}" rx="15" fill="{colors["bg"]}"/>',
    ]
    # Sol taraf: portre, kendi alanina sigacak sekilde olceklenir
    columns = max(map(len, art))
    box_w = INFO_X - 3 * PAD
    char = min(box_w / columns, (height - 2 * PAD) / len(art) / ROW)
    left = PAD + (box_w - char * columns) / 2
    top = (height - char * ROW * len(art)) / 2
    for i, line in enumerate(art):
        out.append(text(left, top + char * ROW * (i + 0.77), line, char,
                        f'class="text" style="font-size:{char / 0.6:.2f}px"'))
    # Sag taraf: bilgiler
    for i, row in enumerate(rows):
        column = 0
        for content, kind in row:
            out.append(text(INFO_X + column * CHAR, PAD + LINE * i + 17, content, CHAR, f'class="{kind}"'))
            column += len(content)
    out.append("</svg>\n")
    return "\n".join(part for part in out if part)


def main():
    rows = build_rows()
    for theme in THEMES:
        art = (ROOT / f"ascii_{theme}.txt").read_text(encoding="utf-8").splitlines()
        (ROOT / f"{theme}_mode.svg").write_text(render(theme, rows, art), encoding="utf-8")
    print("Kart guncellendi: dark_mode.svg, light_mode.svg")


if __name__ == "__main__":
    main()
