"""Build t3codex.json, the file T3 Code imports, from src/.

    python3 build.py             write t3codex.json
    python3 build.py --install   also publish it to T3 Code on this machine

--install writes ~/.t3/userdata/themes/t3codex.json (or the directory given
after the flag). T3 Code watches that directory and restyles open windows on
every change; select the theme once with `t3 theme set t3codex`.

src/theme.css    custom CSS, one commented section per area of the app
src/colors.json  every T3 Code color role as [light, dark], in named groups
src/icons/       icons (Hugeicons and one arrow), inlined into the CSS
"""

import json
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


def data_uri(svg):
    # '#' must be encoded: a raw '#' starts a URL fragment and cuts the image.
    svg = " ".join(line.strip() for line in svg.splitlines())
    return "data:image/svg+xml," + urllib.parse.quote(svg, safe=" /:='.,-()")


def read_palette(path):
    light, dark = {}, {}
    for group, roles in json.loads(path.read_text()).items():
        if group.startswith("_"):
            continue
        for role, pair in roles.items():
            if role in light:
                raise SystemExit(f"colors.json: {role} appears twice")
            if not (isinstance(pair, list) and len(pair) == 2
                    and all(re.fullmatch(r"#[0-9a-fA-F]{6}", c) for c in pair)):
                raise SystemExit(f"colors.json: {role} needs [light, dark] hex colors")
            light[role], dark[role] = pair
    return {"light": light, "dark": dark}


def main():
    css = (ROOT / "src" / "theme.css").read_text()
    for name in ("new", "search", "projects", "settle", "snooze", "scroll-down"):
        icon = (ROOT / "src" / "icons" / f"{name}.svg").read_text()
        icon = re.sub(r"<!--.*?-->", "", icon, flags=re.S).strip()
        css = css.replace(f"__ICON_{name.upper().replace('-', '_')}__", data_uri(icon))
    if "\\" in css:
        raise SystemExit("theme.css: T3 Code drops declarations that contain a backslash")
    if len(css) > MAX_CSS:
        raise SystemExit(f"theme.css: {len(css)} characters, T3 Code allows {MAX_CSS}")
    bare = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    if bare.count("{") != bare.count("}"):
        raise SystemExit("theme.css: unbalanced braces")

    colors = read_palette(ROOT / "src" / "colors.json")
    theme = {
        "version": 1,
        "id": THEME_ID,
        "name": "T3 Codex",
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
