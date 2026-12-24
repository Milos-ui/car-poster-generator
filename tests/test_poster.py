import json
import subprocess
import sys
from pathlib import Path

import pytest

from car_poster.poster import build_html, load_config
from car_poster.shapes import SHAPES, render_car

ROOT = Path(__file__).resolve().parents[1]
SAMPLE = ROOT / "examples" / "sample-poster.json"


def test_all_shapes_render():
    for i, name in enumerate(SHAPES):
        svg = render_car(name, i)
        assert svg.startswith("<svg") and f'id="car{i}"' in svg


def test_custom_color_and_validation():
    assert "#123456" in render_car("sedan-classic", 0, "#123456")
    with pytest.raises(ValueError):
        render_car("sedan-classic", 0, "red")
    with pytest.raises(ValueError):
        render_car("nope")


def test_html_escapes_user_text():
    cfg = {"heading": "<b>x</b>", "cars": [{"shape": "wagon-classic", "title": "A & B"}]}
    doc = build_html(cfg)
    assert "<b>x</b>" not in doc and "&lt;b&gt;x" in doc and "A &amp; B" in doc


def test_config_validation(tmp_path):
    bad = tmp_path / "bad.json"
    bad.write_text(json.dumps({"cars": []}))
    with pytest.raises(ValueError):
        load_config(bad)
    bad.write_text(json.dumps({"cars": [{"shape": "spaceship"}]}))
    with pytest.raises(ValueError):
        load_config(bad)


def test_bundled_fonts_have_licenses():
    fonts = ROOT / "fonts"
    assert (fonts / "OFL-Anton.txt").exists() and (fonts / "OFL-Barlow.txt").exists()
    assert (fonts / "LICENSE-Apache-2.0-Yellowtail.txt").exists()


def test_cli_html_only(tmp_path):
    out = tmp_path / "p.png"
    r = subprocess.run([sys.executable, "-m", "car_poster", str(SAMPLE), "--html-only", "-o", str(out)],
                       cwd=ROOT, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert (tmp_path / "p.html").read_text().count("<svg") == 4


def test_cli_png(tmp_path):
    pytest.importorskip("playwright")
    out = tmp_path / "p.png"
    r = subprocess.run([sys.executable, "-m", "car_poster", str(SAMPLE), "-o", str(out)],
                       cwd=ROOT, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert out.read_bytes()[:8] == b"\x89PNG\r\n\x1a\n"
