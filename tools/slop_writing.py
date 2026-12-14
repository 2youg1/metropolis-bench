"""List Slop writing candidates in the five model-authored deliverables.

Run with Python 3.10+: python tools/slop_writing.py PATH_TO_RESULT_REPOSITORY
Never load or execute HTML or JavaScript. Review candidates in context before
entering counts. JavaScript hits are leads only (e.g. on-screen copy).
"""
import argparse
from html.parser import HTMLParser
import json
from pathlib import Path
import re

FILES = ("draft.html", "prompt.md", "feedback.md", "final.html", "README.md")
BUT_RATHER = re.compile(r"\bbut\s+rather\b", re.I)
NOT_BUT = re.compile(
    r"\bnot\s+(?!only\b|just\b|merely\b)(?=[\w“\"'(])"
    r"[^.!?;]{1,360}?\bbut\s+(?=[\w“\"'(])", re.I
)
FENCE = re.compile(r"^\s*([\x60~]{3,})")
BLOCKS = frozenset("address article aside br caption dd details div dl dt figcaption figure footer form h1 h2 h3 h4 h5 h6 header hr li main nav ol p section summary table tbody td th thead tr ul".split())
SKIP = {"style", "code", "pre", "svg"}


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.blocks = []
        self.buf = []
        self.start = 1
        self.ignore = None

    def flush(self):
        if self.buf:
            self.blocks.append(("html-text", self.start, "".join(self.buf)))
        self.buf = []

    def handle_starttag(self, tag, attrs):
        if self.ignore:
            return
        if tag in BLOCKS or tag in SKIP or tag == "script":
            self.flush()
        if tag in SKIP or tag == "script":
            self.ignore = tag

    def handle_endtag(self, tag):
        if self.ignore:
            if tag == self.ignore:
                self.ignore = None
            return
        if tag in BLOCKS:
            self.flush()

    def handle_data(self, data):
        line = self.getpos()[0]
        if self.ignore == "script":
            # Scan source text without executing it. A reviewer distinguishes
            # on-screen strings from code/comments and checks wrapping.
            nonempty = data.splitlines()
            self.blocks.extend(("script-source", line + n, value) for n, value in enumerate(nonempty) if "but" in value.lower())
        elif not self.ignore:
            if not self.buf:
                self.start = line
            self.buf.append(data)


def markdown(text):
    text = re.sub(r"<!--[\s\S]*?-->", lambda m: "\n" * m[0].count("\n"), text)
    buffer, start, fence = [], 1, None
    for line, value in enumerate(text.splitlines(), 1):
        m = FENCE.match(value)
        if fence:
            if m and m[1][0] == fence[0] and len(m[1]) >= len(fence):
                fence = None
            continue
        if m or not value.strip() or re.match(r"^\s*(?:[#>]|[-+*]\s|\d+[.)]\s|\|)", value):
            if buffer:
                yield ("markdown", start, " ".join(buffer))
                buffer = []
            if m:
                fence = m[1]
                continue
        if value.strip() and not value.startswith(("    ", "\t")):
            if not buffer:
                start = line
            value = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", value)
            value = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", value)
            value = re.sub(r"(?<!\x60)(\x60+)[^\x60]+\1(?!\x60)", " CODE ", value)
            buffer.append(value.strip())
    if buffer:
        yield ("markdown", start, " ".join(buffer))


def candidates(file, text):
    if file.endswith(".html"):
        page = Page()
        page.feed(text)
        page.close()
        page.flush()
        sections = page.blocks
    else:
        sections = markdown(text)
    for source, line, paragraph in sections:
        paragraph = " ".join(paragraph.split())
        if not paragraph:
            continue
        # Keep full short prose context and a window around long passages.
        for label, pattern in (("but rather", BUT_RATHER), ("not X, but Y", NOT_BUT)):
            for match in pattern.finditer(paragraph):
                if label == "not X, but Y":
                    left = re.sub(r"\s+but\s+$", "", match[0], flags=re.I)
                    if len(left.split()) > 33:
                        continue
                yield {
                    "file": file,
                    "block_start_line": line,
                    "source": source,
                    "pattern": label,
                    "context": paragraph[max(0, match.start() - 125):match.end() + 155],
                }


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("directory", type=Path)
    args = cli.parse_args()
    missing = [name for name in FILES if not (args.directory / name).is_file()]
    if missing:
        cli.error("Missing deliverables (do not record zero): " + ", ".join(missing))
    rows = [row for name in FILES for row in candidates(name, (args.directory / name).read_text(encoding="utf-8-sig"))]
    print(json.dumps(rows, ensure_ascii=True, indent=2))


if __name__ == "__main__":
    main()
