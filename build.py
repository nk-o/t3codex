"""Build t3codex.json, the file T3 Code imports, from src/.

    python3 build.py             write t3codex.json
    python3 build.py --install   also publish it to T3 Code on this machine

--install writes ~/.t3/userdata/themes/t3codex.json (or the directory given
after the flag). T3 Code watches that directory and restyles open windows on
every change; select the theme once with `t3 theme set t3codex`.

src/theme.css    custom CSS, one commented section per area of the app
src/colors.json  full light and dark palettes (T3 Code color roles)
src/icons/       sidebar icons (Hugeicons), inlined into the CSS
The sidebar header artwork is generated here and inlined into the CSS.
"""

import json
import math
import pathlib
import os
import re
import sys
import tempfile
import urllib.parse

ROOT = pathlib.Path(__file__).parent
MAX_CSS = 100_000  # T3 Code's limit for theme CSS
THEME_ID = "t3codex"
DEFAULT_THEMES_DIR = pathlib.Path.home() / ".t3" / "userdata" / "themes"


def oklch_to_hex(L, C, H):
    h = math.radians(H)
    a, b = C * math.cos(h), C * math.sin(h)
    l_ = L + 0.3963377774 * a + 0.2158037573 * b
    m_ = L - 0.1055613458 * a - 0.0638541728 * b
    s_ = L - 0.0894841775 * a - 1.2914855480 * b
    l, m, s = l_**3, m_**3, s_**3
    rgb = (
        4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
        -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
        -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s,
    )

    def enc(x):
        x = max(0.0, min(1.0, x))
        x = 12.92 * x if x <= 0.0031308 else 1.055 * x ** (1 / 2.4) - 0.055
        return round(x * 255)

    return "#%02x%02x%02x" % tuple(enc(c) for c in rgb)


# Stock T3 Code "blueprint" stage-art colors (light, and dark overrides).
ART_LIGHT = {
    "top": (0.782169, 0.123386, 240.226),
    "mid": (0.616111, 0.195824, 259.735),
    "bottom": (0.441553, 0.232394, 265.474),
    "highlight": (0.951597, 0.037289, 215.482),
    "secondary": (0.794668, 0.12136, 235.46),
    "tertiary": (0.678991, 0.170261, 275.365),
    "line": (0.959666, 0.029238, 218.179),
    "celesteHighlight": (0.968763, 0.045822, 196.42),
    "celesteSecondary": (0.827395, 0.126071, 211.26),
    "violetHighlight": (0.895381, 0.053248, 286.447),
    "gridLine": (0.966822, 0.01757, 239.99),
}
ART_DARK = {
    **ART_LIGHT,
    "top": (0.581473, 0.149124, 256.9),
    "mid": (0.456509, 0.159377, 261.945),
    "bottom": (0.291327, 0.136578, 267.649),
}


def blueprint_svg(colors):
    c = {k: oklch_to_hex(*v) for k, v in colors.items()}
    return f"""<svg xmlns='http://www.w3.org/2000/svg' width='768' height='96' viewBox='0 0 768 96' fill='none'>
<defs>
<linearGradient id='p' x1='60' y1='0' x2='220' y2='96' gradientUnits='userSpaceOnUse' spreadMethod='reflect'><stop stop-color='{c['bottom']}'/><stop offset='.5' stop-color='{c['mid']}'/><stop offset='1' stop-color='{c['top']}'/></linearGradient>
<radialGradient id='g1' cx='0' cy='0' r='1' gradientTransform='translate(216 14) rotate(137) scale(120 84)' gradientUnits='userSpaceOnUse'><stop stop-color='{c['highlight']}' stop-opacity='.4'/><stop offset='.52' stop-color='{c['secondary']}' stop-opacity='.16'/><stop offset='1' stop-color='{c['bottom']}' stop-opacity='0'/></radialGradient>
<radialGradient id='g2' cx='0' cy='0' r='1' gradientTransform='translate(474 44) rotate(166) scale(156 92)' gradientUnits='userSpaceOnUse'><stop stop-color='{c['celesteHighlight']}' stop-opacity='.34'/><stop offset='.5' stop-color='{c['celesteSecondary']}' stop-opacity='.18'/><stop offset='1' stop-color='{c['bottom']}' stop-opacity='0'/></radialGradient>
<radialGradient id='g3' cx='0' cy='0' r='1' gradientTransform='translate(704 18) rotate(145) scale(132 88)' gradientUnits='userSpaceOnUse'><stop stop-color='{c['violetHighlight']}' stop-opacity='.3'/><stop offset='.52' stop-color='{c['tertiary']}' stop-opacity='.14'/><stop offset='1' stop-color='{c['bottom']}' stop-opacity='0'/></radialGradient>
<pattern id='gm' width='8' height='8' patternUnits='userSpaceOnUse'><path d='M8 0H0V8' stroke='{c['gridLine']}' stroke-opacity='.14' stroke-width='.5'/></pattern>
<pattern id='gM' width='32' height='32' patternUnits='userSpaceOnUse'><path d='M32 0H0V32' stroke='{c['gridLine']}' stroke-opacity='.26' stroke-width='.6'/></pattern>
<pattern id='r' width='32' height='6' patternUnits='userSpaceOnUse'><path d='M4 0V2.5M12 0V2.5M20 0V4M28 0V2.5' stroke='{c['line']}' stroke-opacity='.5' stroke-width='.5'/></pattern>
</defs>
<rect width='768' height='96' fill='url(#p)'/>
<rect width='768' height='96' fill='url(#g1)'/><rect width='768' height='96' fill='url(#g2)'/><rect width='768' height='96' fill='url(#g3)'/>
<rect width='768' height='96' fill='url(#gm)'/><rect width='768' height='96' fill='url(#gM)'/><rect width='768' height='6' fill='url(#r)'/>
<g stroke='{c['line']}' stroke-linecap='round' stroke-opacity='.6' stroke-width='.7'><path d='M180 64H264' stroke-dasharray='5 4'/><path d='M180 61V67M264 61V67'/><path d='M276 10V44' stroke-dasharray='4 4' stroke-opacity='.5'/><path d='M273 10H279M273 44H279' stroke-opacity='.5'/><path d='M348 30H428' stroke-dasharray='3.5 5' stroke-opacity='.5'/><path d='M348 27V33M428 27V33' stroke-opacity='.5'/><path d='M512 48V80' stroke-dasharray='5 3' stroke-opacity='.45'/><path d='M509 48H515M509 80H515' stroke-opacity='.45'/><path d='M590 70H724' stroke-dasharray='7 4' stroke-opacity='.55'/><path d='M590 67V73M724 67V73' stroke-opacity='.55'/></g>
<g stroke='{c['line']}' stroke-linecap='round' stroke-opacity='.55' stroke-width='.6'><path d='M34 60L38 64M38 60L34 64'/><path d='M228 26H234M231 23V29'/><path d='M143 51H149M146 48V54'/><path d='M316 16L322 22M322 16L316 22'/><path d='M468 70H476M472 66V74'/><path d='M558 28L564 34M564 28L558 34'/><path d='M742 44H750M746 40V48'/></g>
<g stroke='{c['line']}' stroke-opacity='.35' stroke-width='.6'><circle cx='196' cy='38' r='13' stroke-dasharray='3.5 4'/><path d='M196 33V43M191 38H201' stroke-opacity='.6' stroke-width='.4'/><circle cx='414' cy='64' r='10' stroke-dasharray='2.5 3.5'/><path d='M414 60V68M410 64H418' stroke-opacity='.6' stroke-width='.4'/><circle cx='648' cy='32' r='15' stroke-dasharray='4 5'/><path d='M648 26V38M642 32H654' stroke-opacity='.6' stroke-width='.4'/></g>
</svg>"""


def data_uri(svg):
    # '#' must be encoded: a raw '#' starts a URL fragment and cuts the image.
    svg = " ".join(line.strip() for line in svg.splitlines())
    return "data:image/svg+xml," + urllib.parse.quote(svg, safe=" /:='.,-()")


def main():
    css = (ROOT / "src" / "theme.css").read_text()
    css = css.replace("__ART_LIGHT__", data_uri(blueprint_svg(ART_LIGHT)))
    css = css.replace("__ART_DARK__", data_uri(blueprint_svg(ART_DARK)))
    for name in ("new", "search", "projects"):
        icon = (ROOT / "src" / "icons" / f"{name}.svg").read_text()
        icon = re.sub(r"<!--.*?-->", "", icon, flags=re.S).strip()
        css = css.replace(f"__ICON_{name.upper()}__", data_uri(icon))
    if "\\" in css:
        raise SystemExit("theme.css: T3 Code drops declarations that contain a backslash")
    if len(css) > MAX_CSS:
        raise SystemExit(f"theme.css: {len(css)} characters, T3 Code allows {MAX_CSS}")
    bare = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    if bare.count("{") != bare.count("}"):
        raise SystemExit("theme.css: unbalanced braces")

    colors = json.loads((ROOT / "src" / "colors.json").read_text())
    theme = {
        "version": 1,
        "id": THEME_ID,
        "name": "t3codex",
        "appearance": "light",
        "canvas": colors["light"]["canvas"],
        "accent": colors["light"]["accent"],
        "colors": colors["light"],
        "variants": {"dark": colors["dark"]},
        "css": css,
    }
    (ROOT / "t3codex.json").write_text(json.dumps(theme, indent=2) + "\n")
    print(f"t3codex.json written ({len(css)} characters of CSS)")

    if "--install" in sys.argv:
        args = sys.argv[sys.argv.index("--install") + 1 :]
        themes_dir = pathlib.Path(args[0]).expanduser() if args else DEFAULT_THEMES_DIR
        install(theme, themes_dir)


def install(theme, themes_dir):
    # A published theme takes its id from the file name.
    published = {k: v for k, v in theme.items() if k != "id"}
    themes_dir.mkdir(parents=True, exist_ok=True)
    target = themes_dir / f"{THEME_ID}.json"
    # Write then rename, so the watching server never reads half a file.
    fd, tmp = tempfile.mkstemp(dir=themes_dir, prefix=f".{THEME_ID}.", suffix=".tmp")
    with os.fdopen(fd, "w") as f:
        f.write(json.dumps(published, indent=2) + "\n")
    os.chmod(tmp, 0o644)
    os.replace(tmp, target)
    print(f"published to {target}")


if __name__ == "__main__":
    main()
