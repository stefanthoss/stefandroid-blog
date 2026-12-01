# Upstream theme: svbhack

Vendored copy of the [Pelican svbhack theme](https://github.com/gfidente/pelican-svbhack)
(MIT licensed, see `LICENSE`), based on upstream commit:

    60a7f3fe0e1aa7f30fe840caf2d5ff44f6dc2f44  (2024-09-12)

Why vendored instead of installed: the theme is not published on PyPI. Site-specific
markup does **not** live here - it lives in `../../templates/`, which is registered as
`THEME_TEMPLATES_OVERRIDES` and takes precedence over these files. Those overrides extend
the originals through Pelican's `!theme/` prefix, so the theme keeps rendering the page and
only the additions are ours. Keep this directory identical to upstream so it stays easy to
diff.

Local changes to this directory (one commit-sized deviation each, keep them listed here):

- `templates/base.html`: removed upstream's commented-out "client-side less" block, which
  loaded less.js from the cdnjs CDN to compile `static/css/style.less` in the browser. This
  site loads the precompiled `style.css`; `style.less` is still copied to
  `/theme/css/style.less` by Pelican, unreferenced. Commented-out markup that points at a
  CDN is a bad thing to leave in a template.

Fonts: upstream loads PT Sans/Serif/Mono from Google Fonts unless
`USE_GENERIC_FONT_FAMILIES = True`, which is what this site sets - the
Content-Security-Policy only allows `self` and `*.stefandroid.com`. The CSS falls back to
system fonts (`'PT Sans', sans-serif` → `sans-serif`).
