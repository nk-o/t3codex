# T3 Codex

![T3 Codex: T3 Code, as calm as Codex](./docs/banner.png)

A calm, light theme for [T3 Code](https://github.com/pingdotgg/t3code), in the spirit of the Codex and Grok apps.

- A soft grey sidebar with a filled **New** button
- Chat bubbles: yours dark, the agent's light grey
- Gentle shadows on menus, popovers and dialogs
- Cleaner settings
- Works in light and dark mode

## Install

1. Download [`t3codex.json`](./t3codex.json).
2. In T3 Code, open **Settings → Appearance**, add a theme and pick the file.

To update, download the file again and import it the same way.

## Make it yours

Change `src/theme.css` (every part is labelled; colors, shadows and corner radii sit at the top) or the colors in `src/colors.json` (each one is a `[light, dark]` pair), then run:

```sh
python3 build.py --install
t3 theme set t3codex   # first time only
```

T3 Code picks up every change right away, no restart needed. If you imported the theme by hand before, remove that copy in Settings → Appearance first.

## License

[MIT](./LICENSE). Icons by [Hugeicons](https://hugeicons.com).
