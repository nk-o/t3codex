# t3codex

A light, quiet theme for [T3 Code](https://github.com/pingdotgg/t3code), inspired by the Codex and Grok desktop apps. It keeps the stock T3 Code palette and changes only what makes the app feel calmer:

- Light grey sidebar with filled, rounded hover and active rows and a quiet divider
- "New thread" and "Projects" as labelled rows under Search
- The blueprint header artwork, which T3 Code normally shows only for built-in themes
- Chat bubbles: a dark bubble for your messages and a light grey bubble for agent replies, both up to 560px wide and slightly larger text
- "Comfortable" chat width set to 960px ("Wide" and "Full" are unchanged)
- Menus, popovers, hover cards and the thread details card with a hairline ring and soft layered shadows (after [reuse.sh/shadows](https://reuse.sh/shadows))
- Solid white composer

Works in light and dark mode.

## Install

1. Download [`t3codex.json`](./t3codex.json).
2. In T3 Code open **Settings → Appearance**, add a theme and choose the file.
3. To update, import the new file again and choose to update the existing theme.

## Edit

- `src/theme.css` holds the custom CSS. Each section has a comment naming the part of the app it styles; delete a section to get the stock look back for that part.
- `src/colors.json` holds the full light and dark palettes, using T3 Code's color roles.
- `python3 build.py` writes `t3codex.json`. It needs only Python 3.

The CSS prefers T3 Code's documented stable selectors and color roles, so app updates should not break it. A few rules (header text over the artwork, the rows under Search) rely on page structure; if an update changes it, those parts fall back to the stock look.

## License

[MIT](./LICENSE)
