"""Build the light and dark profile banners (assets/banner-light.svg, assets/banner-dark.svg).

Run: python scripts/build_banner_profile.py
"""
import random
from pathlib import Path

W, H = 1280, 300
FONT = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Helvetica, Arial, sans-serif"
FONT_TH = "'Noto Sans Thai', 'Leelawadee UI', 'Segoe UI', Tahoma, sans-serif"

THEMES = {
    "light": dict(bg="#FFFFFF", line="#D1D9E0", ink="#1F2328", muted="#59636E",
                  accent="#0969DA", cell=["#EFF2F5", "#ACEEBB", "#4AC26B", "#2DA44E", "#116329"],
                  chip_bg="#DAFBE1", chip_ink="#116329"),
    "dark": dict(bg="#0D1117", line="#3D444D", ink="#F0F6FC", muted="#9198A1",
                 accent="#4493F8", cell=["#151B23", "#033A16", "#196C2E", "#2EA043", "#56D364"],
                 chip_bg="#0F2D1A", chip_ink="#56D364"),
}


def grid(t):
    # Decorative contribution-style field on the right; seeded so both themes match.
    rng = random.Random(2026)
    size, gap = 14, 4
    cols, rows = 26, 7
    x0 = W - 56 - cols * (size + gap) + gap
    y0 = (H - rows * (size + gap) + gap) // 2
    out = []
    for c in range(cols):
        # density rises toward the right edge: more recent weeks, more work
        bias = c / (cols - 1)
        for r in range(rows):
            v = rng.random() * 0.75 + bias * 0.45
            level = 0 if v < 0.35 else 1 if v < 0.55 else 2 if v < 0.75 else 3 if v < 0.95 else 4
            out.append(f'<rect x="{x0 + c * (size + gap)}" y="{y0 + r * (size + gap)}" '
                       f'width="{size}" height="{size}" rx="3" fill="{t["cell"][level]}"/>')
    return "\n  ".join(out)


def banner(name):
    t = THEMES[name]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
  <title id="t">Phirawit Jitnarong, full-stack and AI developer</title>
  <desc id="d">Computer Science student at Burapha University, Thailand. Principal Lead Product Developer at Certrace. Open to 2027 internships.</desc>
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="12" fill="{t['bg']}" stroke="{t['line']}"/>
  {grid(t)}
  <text x="64" y="108" font-family="{FONT}" font-size="52" font-weight="700" fill="{t['ink']}" letter-spacing="-1">Phirawit Jitnarong</text>
  <text x="66" y="146" font-family="{FONT_TH}" font-size="20" fill="{t['muted']}">พีรวิชญ์ จิตณรงค์</text>
  <text x="66" y="194" font-family="{FONT}" font-size="22" font-weight="600" fill="{t['ink']}">Full-stack &amp; AI developer</text>
  <text x="66" y="224" font-family="{FONT}" font-size="18" fill="{t['muted']}">Computer Science, Burapha University  ·  Chonburi, Thailand</text>
  <rect x="64" y="246" width="240" height="30" rx="15" fill="{t['chip_bg']}"/>
  <circle cx="84" cy="261" r="5" fill="{t['chip_ink']}"/>
  <text x="97" y="267" font-family="{FONT}" font-size="15" font-weight="600" fill="{t['chip_ink']}">Open to 2027 internships</text>
</svg>
"""


if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent
    for theme in THEMES:
        (root / "assets" / f"banner-{theme}.svg").write_text(banner(theme), encoding="utf-8")
        print("wrote", f"assets/banner-{theme}.svg")
