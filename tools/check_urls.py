"""Fail if a URL the old site published is missing from the built site."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


# GitHub Pages also serves /foo from foo.html or foo/index.html.
def candidates(url):
    path = url.strip("/") or "index.html"
    if "." in path:
        return [path]
    return [path, f"{path}.html", f"{path}/index.html"]


def main(argv):
    output = Path(argv[1]) if len(argv) > 1 else ROOT / "output"
    baseline = (ROOT / "tools" / "url-baseline.txt").read_text().split()

    missing = [url for url in baseline if not any((output / c).is_file() for c in candidates(url))]
    for url in missing:
        print(f"missing {url} (looked for: {', '.join(candidates(url))})")
    print(f"{len(baseline) - len(missing)}/{len(baseline)} baseline URLs present in {output}/")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
