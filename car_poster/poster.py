"""Build a poster (HTML -> PNG via Playwright, or standalone SVG fallback-free HTML)."""
from __future__ import annotations

import argparse
import html
import json
import sys
from pathlib import Path

from .shapes import SHAPES, render_car

ROOT = Path(__file__).resolve().parents[1]
FONT_DIR = ROOT / "fonts"
WIDTH, HEIGHT = 900, 1200


def load_config(path: Path) -> dict:
    cfg = json.loads(Path(path).read_text("utf-8"))
    cars = cfg.get("cars")
    if not isinstance(cars, list) or not 1 <= len(cars) <= 6:
        raise ValueError("config needs a 'cars' list with 1 to 6 entries")
    for c in cars:
        if c.get("shape", "sedan-classic") not in SHAPES:
            raise ValueError(f"unknown shape '{c.get('shape')}'")
    return cfg


def build_html(cfg: dict, font_dir: Path = FONT_DIR) -> str:
    e = html.escape
    rows = []
    for i, c in enumerate(cfg["cars"]):
        svg = render_car(c.get("shape", "sedan-classic"), i, c.get("color"))
        rows.append(
            f'<div class="r">{svg}<div class="t"><b>{e(str(c.get("year", "")))}</b>'
            f'<span>{e(str(c.get("title", "")))}</span><i>{e(str(c.get("note", "")))}</i></div></div>'
        )
    fonts = "".join(
        f"@font-face{{font-family:{fam};src:url('{(font_dir / fn).resolve().as_uri()}')}}"
        for fam, fn in (("Script", "Yellowtail-Regular.ttf"), ("Display", "Anton-Regular.ttf"), ("Text", "Barlow-Medium.ttf"))
        if (font_dir / fn).exists()
    )
    return f"""<!doctype html><meta charset="utf-8"><style>{fonts}
*{{box-sizing:border-box;margin:0}}
body{{width:{WIDTH}px;height:{HEIGHT}px;background:#f3efe6;color:#1e2023;padding:56px 70px 46px;display:flex;flex-direction:column;align-items:center;
 font-family:Text,'DejaVu Sans',sans-serif}}
h1{{font:400 92px/1 Script,'DejaVu Serif',cursive;transform:rotate(-3deg);color:#8e2323}}
h2{{font:400 62px/1 Display,'DejaVu Sans',sans-serif;letter-spacing:12px;margin:20px 0 14px 12px;text-transform:uppercase}}
.r{{width:560px;text-align:center;flex:1}}svg{{width:470px;display:block;margin:0 auto}}
.t{{font:500 22px/1.2 Text,'DejaVu Sans',sans-serif;display:flex;justify-content:center;gap:14px;align-items:baseline;margin-top:6px}}
.t b{{font:400 25px Display,'DejaVu Sans',sans-serif;color:#8e2323}}.t span{{font-size:25px;text-transform:uppercase;letter-spacing:1.5px}}.t i{{font-style:normal;color:#6d6a63}}
footer{{font:500 21px Text,'DejaVu Sans',sans-serif;letter-spacing:4px;text-transform:uppercase;border-top:2px solid #1e2023;padding-top:14px;width:100%;text-align:center;margin-top:10px}}
</style>
<h1>{e(str(cfg.get("heading", "Our")))}</h1><h2>{e(str(cfg.get("subheading", "Garage")))}</h2>
{''.join(rows)}<footer>{e(str(cfg.get("footer", "")))}</footer>"""


def render_png(html_text: str, out: Path, workdir: Path, scale: int = 2) -> None:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError as exc:
        raise SystemExit("Playwright is not installed. Run: pip install playwright && playwright install chromium") from exc
    page_file = workdir / "poster.html"
    page_file.write_text(html_text, "utf-8")
    with sync_playwright() as p:
        try:
            browser = p.chromium.launch()
        except Exception:
            browser = p.chromium.launch(channel="chrome")  # fall back to an installed Google Chrome
        page = browser.new_page(viewport={"width": WIDTH, "height": HEIGHT}, device_scale_factor=scale)
        page.goto(page_file.resolve().as_uri())
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(300)
        page.screenshot(path=str(out))
        browser.close()


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="car-poster", description="Render a 'garage' poster from a JSON config.")
    ap.add_argument("config", type=Path, help="JSON file, see examples/sample-poster.json")
    ap.add_argument("-o", "--output", type=Path, default=Path("poster.png"))
    ap.add_argument("--html-only", action="store_true", help="write the HTML instead of a PNG (no Playwright needed)")
    ap.add_argument("--scale", type=int, default=2)
    ap.add_argument("--list-shapes", action="store_true")
    args = ap.parse_args(argv)
    if args.list_shapes:
        print("\n".join(SHAPES))
        return 0
    cfg = load_config(args.config)
    doc = build_html(cfg)
    if args.html_only:
        out = args.output.with_suffix(".html")
        out.write_text(doc, "utf-8")
    else:
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            render_png(doc, args.output.resolve(), Path(d), args.scale)
        out = args.output
    print(f"written: {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
