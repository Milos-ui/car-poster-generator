# car-poster-generator

Create a **"garage" poster**: a vertical print with the cars someone owned over the years, each with a year, a short title and a small memory. Cars are drawn as **generic SVG side views** in code. There are no brand logos, no trademarks and no photos.

## Sample

![Sample poster](assets/sample-poster.png)

Generated from [examples/sample-poster.json](examples/sample-poster.json). All texts in the sample are fictional.

## Quickstart

```bash
git clone https://github.com/Milos-ui/car-poster-generator
cd car-poster-generator
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
playwright install chromium      # or use an installed Google Chrome (automatic fallback)

python -m car_poster examples/sample-poster.json -o poster.png
python -m car_poster examples/sample-poster.json --html-only -o poster.png   # writes poster.html, no browser needed
python -m car_poster examples/sample-poster.json --list-shapes
```

## Config format

```json
{
  "heading": "Our",
  "subheading": "Garage",
  "footer": "Every car of a lifetime",
  "cars": [
    {"shape": "wagon-classic", "color": "#d9a520", "year": "1978", "title": "The first one", "note": "Saved up for it"}
  ]
}
```

- 1 to 6 cars.
- `shape`: `wagon-classic`, `sedan-classic`, `wagon-estate`, `wagon-modern`.
- `color`: optional `#rrggbb`.
- All text is HTML-escaped.

## How it works

1. `car_poster/shapes.py` builds each car as inline SVG (body path, windows, wheels, lights).
2. `car_poster/poster.py` lays the cars out in an HTML/CSS page (900 × 1200 px).
3. Playwright renders the page in headless Chromium and saves a PNG at 2× scale (1800 × 2400 px), ready for print layouts.

## Fonts and licences

The bundled fonts are redistributable open-source fonts from Google Fonts:

| Font | Licence |
|---|---|
| Anton | SIL Open Font License 1.1 |
| Barlow | SIL Open Font License 1.1 |
| Yellowtail | Apache License 2.0 |

See [fonts/README.md](fonts/README.md) and the licence files in `fonts/`. The code is MIT licensed.

If you publish posters commercially, check that you do not add brand names, logos or trademarked vehicle designs.

## Tests

```bash
pip install -r requirements-dev.txt
pytest -q
```

## License

MIT, see [LICENSE](LICENSE). Fonts keep their own licences.
