# t3codex

A light, quiet theme for [T3 Code](https://github.com/pingdotgg/t3code), inspired by the Codex and Grok desktop apps. It keeps the stock T3 Code palette and changes only what makes the app feel calmer:

- Light grey sidebar with filled, rounded hover and active rows, tight thread list and a quiet divider
- New (filled), Search and Projects as rows at the top of the sidebar, with [Hugeicons](https://hugeicons.com) icons
- The blueprint header artwork, which T3 Code normally shows only for built-in themes
- Chat bubbles: a dark bubble for your messages and a light grey bubble for agent replies, both up to 560px wide and slightly larger text
- "Comfortable" chat width set to 960px ("Wide" and "Full" are unchanged)
- Menus, popovers, hover cards and the thread details card with a hairline ring and soft layered shadows (after [reuse.sh/shadows](https://reuse.sh/shadows))
- Solid white composer

Works in light and dark mode.

## Install

Live, from a checkout (changes apply as soon as you build):

```sh
python3 build.py --install   # publishes to ~/.t3/userdata/themes/t3codex.json
t3 theme set t3codex         # once: make it this machine's theme
```

T3 Code watches its themes folder, so every later `python3 build.py --install` restyles open windows without a restart.

Or as a file: download [`t3codex.json`](./t3codex.json), then in T3 Code open **Settings → Appearance**, add a theme and choose the file. Re-import it to update.

## Edit

- `src/theme.css` holds the custom CSS. Each section has a comment naming the part of the app it styles; delete a section to get the stock look back for that part.
- `src/colors.json` holds the full light and dark palettes, using T3 Code's color roles.
- `src/icons/` holds the sidebar icons (Hugeicons, MIT).
- `python3 build.py` writes `t3codex.json`; add `--install` to publish it to T3 Code. It needs only Python 3.

The CSS prefers T3 Code's documented stable selectors and color roles, so app updates should not break it. A few rules (header text over the artwork, the rows under Search) rely on page structure; if an update changes it, those parts fall back to the stock look.

## License

[MIT](./LICENSE). Icons from [Hugeicons](https://www.npmjs.com/package/@hugeicons/core-free-icons) free set, MIT.
