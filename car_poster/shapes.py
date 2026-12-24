"""Generic, hand-drawn side-view car illustrations as SVG (no brand shapes, no logos)."""
from __future__ import annotations

LAMP = "#f6e7b4"
TAIL = "#b3261e"


def wheel(x: float, r: float, style: str, cy: float = 240) -> str:
    s = f'<circle cx="{x}" cy="{cy}" r="{r}" fill="#1d1e20"/><circle cx="{x}" cy="{cy}" r="{r * .66:.1f}" fill="#c9ccd0"/>'
    if style == "steel":
        s += f'<circle cx="{x}" cy="{cy}" r="{r * .55:.1f}" fill="#8f949a"/><circle cx="{x}" cy="{cy}" r="{r * .3:.1f}" fill="#e4e6e8"/>'
    else:
        n = 5 if style == "five" else 8
        s += f'<circle cx="{x}" cy="{cy}" r="{r * .58:.1f}" fill="#2b2d30"/>'
        for i in range(n):
            s += (f'<rect x="{x - r * .075:.1f}" y="{cy - r * .6:.1f}" width="{r * .15:.1f}" height="{r * .6:.1f}" '
                  f'fill="#d5d8db" transform="rotate({i * 360 / n:.1f} {x} {cy})"/>')
        s += f'<circle cx="{x}" cy="{cy}" r="{r * .15:.1f}" fill="#d5d8db"/>'
    return s


def car_svg(cid: str, color: str, dark: str, body: str, glass: str, wheels: list[float], r: float,
            style: str, lines: str = "", lights: str = "", trim: str = "") -> str:
    arches = "".join(f'<circle cx="{x}" cy="240" r="{r + 9}" fill="#16171a"/>' for x in wheels)
    return (
        f'<svg viewBox="0 0 1000 300" xmlns="http://www.w3.org/2000/svg"><defs><clipPath id="{cid}"><path d="{body}"/></clipPath></defs>'
        '<ellipse cx="500" cy="284" rx="430" ry="7" fill="#000" opacity=".16"/>'
        f'<path d="{body}" fill="{color}"/><g clip-path="url(#{cid})"><rect y="206" width="1000" height="100" fill="{dark}"/>{arches}</g>'
        f'<path d="{glass}" fill="#26313a"/><g fill="none" stroke="{dark}" stroke-width="3.5" stroke-linecap="round">{lines}</g>'
        f'{trim}{lights}{"".join(wheel(x, r, style) for x in wheels)}</svg>'
    )


SHAPES: dict[str, dict] = {
    "wagon-classic": dict(
        color="#d9a520", dark="#b78612",
        body="M118 236 L116 176 Q117 160 134 157 L318 146 L392 72 Q400 64 414 63 L742 62 Q760 62 770 74 L842 150 Q858 156 860 172 L862 236 Q862 246 850 246 L130 246 Q118 246 118 236 Z",
        glass="M346 146 L408 84 L532 82 L532 146 Z M548 146 L548 82 L668 82 L680 146 Z M696 146 L684 82 L742 82 L804 146 Z",
        wheels=[245, 735], r=44, style="steel",
        lines='<path d="M340 150 L344 226 L530 226 M540 84 L540 226 M540 226 L668 226"/><path d="M560 168 h30 M126 190 H856"/>',
        lights=f'<rect x="116" y="170" width="16" height="26" rx="6" fill="{LAMP}"/><rect x="848" y="168" width="13" height="32" rx="3" fill="{TAIL}"/>',
        trim='<rect x="102" y="212" width="60" height="11" rx="5" fill="#c9ccd0"/><rect x="822" y="212" width="56" height="11" rx="5" fill="#c9ccd0"/>',
    ),
    "sedan-classic": dict(
        color="#8e2323", dark="#6b1717",
        body="M62 232 L62 170 Q62 158 78 156 L318 144 L388 78 Q396 70 410 70 L640 70 Q654 70 664 78 L744 142 L916 148 Q930 150 932 162 L936 232 Q936 246 922 246 L76 246 Q62 246 62 232 Z",
        glass="M344 144 L402 88 L510 88 L510 144 Z M526 144 L526 88 L640 88 L706 144 Z",
        wheels=[218, 768], r=45, style="eight",
        lines='<path d="M336 148 L336 226 L512 226 M518 90 L518 226 L680 226 L700 196 L706 148"/><path d="M356 166 h30 M540 166 h30 M66 188 H932"/>',
        lights=f'<rect x="61" y="164" width="20" height="22" rx="3" fill="{LAMP}"/><rect x="912" y="162" width="22" height="24" rx="2" fill="{TAIL}"/>',
        trim='<rect x="48" y="206" width="78" height="15" rx="4" fill="#26282b"/><rect x="868" y="206" width="78" height="15" rx="4" fill="#26282b"/>',
    ),
    "wagon-estate": dict(
        color="#2c5a45", dark="#1f4333",
        body="M56 230 L58 182 Q62 164 90 158 L306 142 L396 76 Q408 68 426 67 L846 70 Q866 72 876 86 L926 156 Q936 164 937 180 L940 230 Q940 246 924 246 L72 246 Q56 246 56 230 Z",
        glass="M336 142 L412 86 L522 84 L522 142 Z M538 142 L538 84 L670 84 L676 142 Z M692 142 L686 84 L838 87 L888 142 Z",
        wheels=[212, 770], r=46, style="five",
        lines='<path d="M328 146 L326 226 L524 226 M530 86 L530 226 L682 226 L690 192 L684 146"/><path d="M350 164 h32 M556 164 h32 M66 186 Q500 172 936 184"/>',
        lights=f'<path d="M58 182 Q64 166 98 160 L108 160 L96 184 Z" fill="{LAMP}"/><path d="M908 132 L926 156 Q936 164 937 180 L937 190 L918 190 Z" fill="{TAIL}"/>',
        trim='<path d="M430 58 H834" stroke="#26282b" stroke-width="7" stroke-linecap="round"/><path d="M470 60 v10 M800 60 v11" stroke="#26282b" stroke-width="7"/>',
    ),
    "wagon-modern": dict(
        color="#3f6d92", dark="#2c5071",
        body="M88 226 L88 166 Q92 144 124 138 L298 120 L394 54 Q408 46 428 45 L748 46 Q776 48 794 62 L874 122 Q898 134 902 158 L906 226 Q906 244 890 244 L104 244 Q88 244 88 226 Z",
        glass="M332 120 L414 66 L530 64 L530 120 Z M546 120 L546 64 L676 65 L690 120 Z M706 120 L694 66 L746 67 Q766 68 778 78 L826 120 Z",
        wheels=[236, 756], r=54, style="five",
        lines='<path d="M320 126 L318 214 L530 214 M538 66 L538 214 L672 214 L692 180 L698 126"/><path d="M350 144 h34 M562 144 h34 M100 172 Q500 162 900 170"/>',
        lights=f'<path d="M90 158 Q96 140 128 134 L160 134 L140 156 Z" fill="{LAMP}"/><path d="M850 124 L874 122 Q892 128 896 140 L870 152 Z" fill="{TAIL}"/>',
        trim='<path d="M88 226 h818" stroke="#26282b" stroke-width="13"/>',
    ),
}


def _darken(hex_color: str, amount: float = 0.18) -> str:
    rgb = [int(hex_color[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{int(v * (1 - amount)):02x}" for v in rgb)


def render_car(shape: str, index: int = 0, color: str | None = None) -> str:
    if shape not in SHAPES:
        raise ValueError(f"unknown shape '{shape}'. Available: {', '.join(SHAPES)}")
    s = dict(SHAPES[shape])
    if color:
        if len(color) != 7 or not color.startswith("#"):
            raise ValueError("color must be #rrggbb")
        int(color[1:], 16)
        s["color"], s["dark"] = color, _darken(color)
    return car_svg(f"car{index}", s["color"], s["dark"], s["body"], s["glass"], s["wheels"], s["r"],
                   s["style"], s["lines"], s["lights"], s["trim"])
