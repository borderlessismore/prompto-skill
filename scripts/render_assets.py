#!/usr/bin/env python3
"""Render Prompto's brand images (README header + store assets) from HTML.

Usage:  python3 scripts/render_assets.py
Needs:  pip install playwright && playwright install chromium
Fonts:  Archivo Black, DM Sans, DejaVu Sans Mono (any similar font works as a fallback)

Edit the copy or colours below and re-run; every asset updates together.
"""
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
LOGO = (ROOT / "design" / "logo.svg").read_text()

INK, INK2, CORAL, SUN, MINT, LILAC, CREAM = "#17123A", "#241C55", "#FF6B5B", "#FFC94D", "#4FE3C1", "#B9A7FF", "#FFF7EC"

CSS = f"""
* {{ margin:0; padding:0; box-sizing:border-box; }}
body {{ width:var(--w); height:var(--h); overflow:hidden; font-family:'DM Sans',sans-serif; color:{CREAM};
  background:
    radial-gradient(circle at 85% 15%, rgba(255,107,91,.28), transparent 38%),
    radial-gradient(circle at 10% 95%, rgba(79,227,193,.18), transparent 40%),
    radial-gradient(circle at 55% 60%, rgba(185,167,255,.10), transparent 50%),
    {INK}; position:relative; }}
.dots {{ position:absolute; inset:0; background-image:radial-gradient(rgba(255,247,236,.07) 1.5px, transparent 1.5px);
  background-size:28px 28px; }}
.wrap {{ position:relative; height:100%; display:flex; align-items:center; gap:var(--gap); padding:0 var(--pad); }}
.left {{ flex:1.05; }}
.brand {{ display:flex; align-items:center; gap:calc(var(--u)*1.1); }}
.brand svg {{ width:calc(var(--u)*5.2); height:calc(var(--u)*5.2); flex:none; }}
.word {{ font-family:'Archivo Black',sans-serif; font-size:calc(var(--u)*5.6); letter-spacing:-.02em; line-height:1; }}
.word b {{ color:{CORAL}; font-weight:400; }}
.tag {{ font-family:'Archivo Black',sans-serif; font-size:calc(var(--u)*2.2); margin-top:calc(var(--u)*1.4); line-height:1.1; }}
.tag em {{ font-style:normal; color:{SUN}; }}
.sub {{ font-size:calc(var(--u)*1.15); opacity:.82; margin-top:calc(var(--u)*.9); line-height:1.45; max-width:30em; }}
.chips {{ display:flex; gap:calc(var(--u)*.55); margin-top:calc(var(--u)*1.3); flex-wrap:wrap; }}
.chip {{ font-weight:700; font-size:calc(var(--u)*.92); padding:calc(var(--u)*.38) calc(var(--u)*.85); border-radius:999px;
  border:2px solid rgba(255,247,236,.22); }}
.chip:nth-child(1) {{ background:{CORAL}; border-color:{CORAL}; color:{INK}; }}
.chip:nth-child(2) {{ background:{SUN}; border-color:{SUN}; color:{INK}; }}
.chip:nth-child(3) {{ background:{MINT}; border-color:{MINT}; color:{INK}; }}
.chip:nth-child(4) {{ background:{LILAC}; border-color:{LILAC}; color:{INK}; }}
.credit {{ position:absolute; left:var(--pad); bottom:calc(var(--u)*1.1); font-size:calc(var(--u)*.85); opacity:.6; }}
.credit b {{ color:{SUN}; }}
.card {{ flex:1; background:{INK2}; border:2px solid rgba(255,247,236,.12); border-radius:calc(var(--u)*1.2);
  padding:calc(var(--u)*1.2); box-shadow:0 30px 60px rgba(0,0,0,.35), 0 0 0 calc(var(--u)*.5) rgba(255,107,91,.08);
  transform:rotate(1deg); }}
.card .top {{ display:flex; justify-content:space-between; align-items:center; font-weight:700; font-size:calc(var(--u)*1); }}
.score {{ font-family:'Archivo Black',sans-serif; font-size:calc(var(--u)*.95); background:{MINT}; color:{INK};
  padding:calc(var(--u)*.3) calc(var(--u)*.75); border-radius:999px; }}
.score s {{ opacity:.55; }}
.mono {{ font-family:'DejaVu Sans Mono',monospace; font-size:calc(var(--u)*.78); line-height:1.55; }}
.before {{ margin-top:calc(var(--u)*1); padding:calc(var(--u)*.7) calc(var(--u)*.9); border-radius:calc(var(--u)*.6);
  background:rgba(255,107,91,.12); color:#ffb3aa; text-decoration:line-through; text-decoration-color:{CORAL}; }}
.arrow {{ text-align:center; color:{SUN}; font-size:calc(var(--u)*1.3); margin:calc(var(--u)*.35) 0; }}
.after {{ padding:calc(var(--u)*.8) calc(var(--u)*.9); border-radius:calc(var(--u)*.6); background:rgba(79,227,193,.09); color:{CREAM}; }}
.after .t {{ color:{LILAC}; }}
.tags {{ display:flex; gap:calc(var(--u)*.4); flex-wrap:wrap; margin-top:calc(var(--u)*.9); }}
.tags span {{ font-family:'DejaVu Sans Mono',monospace; font-size:calc(var(--u)*.72); padding:calc(var(--u)*.22) calc(var(--u)*.55);
  border-radius:calc(var(--u)*.4); background:rgba(255,201,77,.15); color:{SUN}; }}
.sq {{ display:flex; flex-direction:column; align-items:center; justify-content:center; height:100%; position:relative; }}
.sq svg {{ width:var(--logo); height:var(--logo); }}
.sq .word {{ margin-top:calc(var(--u)*1.2); }}
.sq .mini {{ margin-top:calc(var(--u)*.6); font-weight:700; font-size:calc(var(--u)*1.05); opacity:.8; letter-spacing:.04em; }}
"""

CARD = """
<div class="card">
  <div class="top"><span><span style="color:#FF6B5B">●</span> Prompto · Redesign</span><span class="score"><s>17</s> → 88</span></div>
  <div class="before mono">write a blog post about remote work, make it good</div>
  <div class="arrow">▼</div>
  <div class="after mono">
    <span class="t">&lt;context&gt;</span> For [team leads] choosing a policy<br>
    <span class="t">&lt;success_criteria&gt;</span><br>
    &nbsp;· opens with a concrete scene<br>
    &nbsp;· 3 points, each with an example<br>
    <span class="t">&lt;format&gt;</span> ~800 words · warm tone
  </div>
  <div class="tags"><span>[success-criteria]</span><span>[audience]</span><span>[output-spec]</span></div>
</div>"""


def hero(sub: str, chips: bool = True, card: bool = True, credit: bool = True) -> str:
    chip_html = '<div class="chips"><span class="chip">Check</span><span class="chip">Analyse</span>' \
                '<span class="chip">Redesign</span><span class="chip">Learn</span></div>' if chips else ""
    return f"""<div class="dots"></div><div class="wrap"><div class="left">
      <div class="brand">{LOGO}<div class="word">Prompt<b>o</b></div></div>
      <div class="tag">Prompts, made <em>presto.</em></div>
      <div class="sub">{sub}</div>{chip_html}</div>{CARD if card else ""}</div>
      {'<div class="credit">a Claude skill by <b>Bo</b> · beborderless.io</div>' if credit else ""}"""


SUB = "Your prompt coach inside Claude. Scores your prompt, redesigns it, and shows <b>why</b> every change works."

ASSETS = {
    # path: (width, height, css-vars, body)
    "assets/header.png": (1600, 560, "--u:22px;--pad:80px;--gap:64px;", hero(SUB)),
    "marketplace/agensi/social-banner-1280x640.png": (1280, 640, "--u:19px;--pad:64px;--gap:48px;", hero(SUB)),
    "marketplace/gumroad/cover-1280x720.png": (1280, 720, "--u:20px;--pad:64px;--gap:48px;",
        hero("A Claude skill that checks, analyses and redesigns your prompts, and teaches you prompt design as it goes.")),
    "marketplace/agensi/logo-512.png": (512, 512, "--u:20px;--logo:300px;",
        f'<div class="dots"></div><div class="sq">{LOGO}</div>'),
    "marketplace/gumroad/thumbnail-600.png": (600, 600, "--u:20px;--logo:250px;",
        f'<div class="dots"></div><div class="sq">{LOGO}<div class="word">Prompt<b>o</b></div>'
        f'<div class="mini">PROMPT COACH FOR CLAUDE</div></div>'),
    "assets/logo.png": (512, 512, "--u:20px;--logo:300px;",
        f'<div class="dots"></div><div class="sq">{LOGO}</div>'),
}


def main() -> None:
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for rel, (w, h, vars_, body) in ASSETS.items():
            out = ROOT / rel
            out.parent.mkdir(parents=True, exist_ok=True)
            page = browser.new_page(viewport={"width": w, "height": h})
            page.set_content(f"<html><head><meta charset='utf-8'><style>:root{{--w:{w}px;--h:{h}px;{vars_}}}{CSS}</style>"
                             f"</head><body>{body}</body></html>")
            page.wait_for_timeout(250)  # let fonts settle
            page.screenshot(path=str(out))
            page.close()
            print(f"rendered {rel} ({w}×{h})")
        browser.close()


if __name__ == "__main__":
    main()
