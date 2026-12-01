# [Stefandroid Blog](https://blog.stefandroid.com/)

[![GitHub Super-Linter][lint-badge]][lint-src]
[![W3C Validation][w3c-badge]][w3c-src]
[![Mozilla HTTP Observatory Grade][mozilla-badge]][mozilla-src]

[lint-badge]: https://github.com/stefanthoss/stefandroid-blog/workflows/Lint%20Code%20Base/badge.svg
[lint-src]: https://github.com/marketplace/actions/super-linter
[w3c-badge]: https://img.shields.io/w3c-validation/html?targetUrl=https%3A%2F%2Fblog.stefandroid.com
[w3c-src]: https://validator.nu/?doc=https%3A%2F%2Fblog.stefandroid.com
[mozilla-badge]: https://img.shields.io/mozilla-observatory/grade/blog.stefandroid.com?publish
[mozilla-src]: https://observatory.mozilla.org/analyze/blog.stefandroid.com

Static site for [blog.stefandroid.com](https://blog.stefandroid.com), built with
[Pelican](https://getpelican.com) and the
[svbhack](https://github.com/gfidente/pelican-svbhack) theme, published to
[GitHub Pages](https://pages.github.com) by GitHub Actions. Comments run on self-hosted
[Remark42](https://remark42.com), analytics on self-hosted
[Plausible](https://plausible.io).

## Requirements

Only [uv](https://docs.astral.sh/uv/):

```bash
uv sync            # once
uv lock --upgrade  # newest versions allowed by pyproject.toml
```

## Preview Locally

```bash
uv sync
uv run pelican -lr  # == pelican --listen --autoreload
```

Then open <http://localhost:8000>.

- Settings for previews live in [`pelicanconf.py`](pelicanconf.py); they use
  `SITEURL = "http://localhost:8000"`, so the built pages are browsable as served files.
- Future-dated (scheduled) posts are hidden, exactly like in the production build. To see
  them anyway, add `--drafts`: `uv run pelican -lr --drafts`.

To preview the real production output (absolute URLs, production `SITEURL`):

```bash
uv run pelican content -o output -s publishconf.py
uv run python -m http.server -d output 8001
```

## Check the Build

```bash
uv run pelican content -o output -s publishconf.py
uv run python tools/check_urls.py output            # every old URL still resolves to a file
```

[`tools/check_urls.py`](tools/check_urls.py) reads `tools/url-baseline.txt` (every URL of
the previous Jekyll site, taken from its sitemap) and fails if the build lost one.

Links are checked with [lychee](https://github.com/lycheeverse/lychee) through
[`lychee-action`](https://github.com/lycheeverse/lychee-action) in
[`link-check.yml`](.github/workflows/link-check.yml). Locally:

```bash
uv run pelican content -o linkcheck -s publishconf.py -e 'SITEURL=""'
docker run --rm -v "$PWD/linkcheck:/site:ro" lycheeverse/lychee:latest \
  --no-progress --root-dir /site \
  --exclude-private --exclude-loopback --exclude-link-local \
  --exclude 'newegg\.com|hetzner\.com/press-release|dslreports\.com/speedtest|cloudfree\.shop' \
  --timeout 25 --max-redirects 5 --max-retries 2 '/site/**/*.html'
```

## Lint

[`linter.yml`](.github/workflows/linter.yml) runs [super-linter](https://super-linter.dev)
on pull requests, and its configuration files sit at the repository root
(`LINTER_RULES_PATH: .`):

| Language / subject | Tool                          | Config               |
| ------------------ | ----------------------------- | -------------------- |
| Markdown           | markdownlint                  | `.markdownlint.json` |
| YAML               | yamllint                      | `.yamllint.yml`      |
| Python             | Ruff (lint and format)        | `pyproject.toml`     |
| Workflows          | actionlint                    | -                    |
| Spelling           | codespell                     | `.codespellrc`       |
| Workflow security  | checkov                       | -                    |
| Dependencies       | trivy (CVEs in `uv.lock`)     | `.trivyignore`       |

Locally, per tool:

```bash
uv run ruff check .
uv run ruff format .
uvx yamllint .github .yamllint.yml
npx --yes markdownlint-cli@0.49.1 "README.md" "content/**/*.md"
git ls-files -z | grep -zv -E '^(templates|themes)/' | xargs -0 uvx --from codespell==2.4.3 codespell
```

## Deploy

Pushing to `main` runs
[`site-deploy.yml`](.github/workflows/site-deploy.yml): build with `publishconf.py` →
`tools/check_urls.py` → integration greps → `actions/upload-pages-artifact` →
`actions/deploy-pages`.

## Writing

Add a file named `YYYY-MM-DD-<slug>.md` to [`content/posts/`](content/posts/):

```markdown
---
Title: "Post title"
Description: "One sentence used for the meta description, Open Graph and Twitter cards."
Tags: [linux, docker]
---

The first paragraph becomes the excerpt on the index page and in the Atom feed.
```

- Images go into `content/assets/images/` and are referenced as
  `/assets/images/foo.png`.
- Link other posts by their absolute path, e.g.
  `[the Plex post](/2021/07/17/install-plex-on-debian.html)`.

## Updating the Pelican Theme

The theme `themes/svbhack/` is a copy.

```bash
git clone --quiet https://github.com/gfidente/pelican-svbhack /tmp/svbhack
cd /tmp/svbhack && git checkout <the commit to move to>
diff -r /tmp/svbhack/themes/svbhack themes/svbhack
```

Apply what you want by copying files over, then:

- Re-apply the local edits listed in
  [`themes/svbhack/UPSTREAM.md`](themes/svbhack/UPSTREAM.md) - the diff shows them as
  missing upstream lines, currently two in `templates/base.html`.
- Keep `USE_GENERIC_FONT_FAMILIES = True` in `pelicanconf.py`, or the theme loads Google
  Fonts again. If upstream adds a new third-party reference, the "no foreign resources"
  check in the build workflow fails, so an update cannot quietly introduce one.
- Check that the theme still includes `modules/analytics.html` in `base.html`, otherwise
  `templates/modules/html_meta.html` stops rendering, and that its template names are
  unchanged - `templates/*.html` extend them by name through the `!theme/` prefix.
- Build and verify before committing:

  ```bash
  uv run pelican content -o output -s publishconf.py
  uv run python tools/check_urls.py output
  ```

- Record the new upstream commit in `themes/svbhack/UPSTREAM.md` in the same commit, so the
  next `diff -r` has a starting point.

## License

[Stefandroid Blog](https://blog.stefandroid.com/) is licensed under
[CC BY-SA 4.0](http://creativecommons.org/licenses/by-sa/4.0/).

The [bender icon](https://thenounproject.com/term/system/333633) by
[Herbert Spencer](https://thenounproject.com/hspencer) is licensed under
[CC BY 3.0](https://creativecommons.org/licenses/by/3.0/).
