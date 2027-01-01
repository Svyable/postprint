#!/usr/bin/env python3
"""Validate the homepage's crawler-visible social preview without network access."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import struct
import zlib

DOCS = Path(__file__).resolve().parents[1] / "docs"
CANONICAL = "https://svyable.github.io/postprint/"
IMAGE = CANONICAL + "share-card-v1.png"

class Head(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_head = False
        self.fields = {}

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "head":
            self.in_head = True
        elif self.in_head:
            name = (attrs.get("property") or attrs.get("name")) if tag == "meta" else None
            value = attrs.get("content")
            if tag == "link" and attrs.get("rel") == "canonical":
                name, value = "canonical", attrs.get("href")
            if name and (name == "canonical" or name.startswith(("og:", "twitter:"))):
                assert name not in self.fields, f"duplicate field: {name}"
                self.fields[name] = value

    def handle_endtag(self, tag):
        if tag == "head":
            self.in_head = False


def validate():
    head = Head()
    head.feed((DOCS / "index.html").read_text(encoding="utf-8"))
    required = {
        "canonical": CANONICAL, "og:url": CANONICAL, "og:type": "website",
        "og:image": IMAGE, "og:image:type": "image/png",
        "og:image:width": "1200", "og:image:height": "630",
        "twitter:card": "summary_large_image", "twitter:image": IMAGE,
    }
    for field, expected in required.items():
        assert head.fields.get(field) == expected, f"missing or incorrect {field}"
    for field in ("og:title", "og:description", "og:image:alt",
                  "twitter:title", "twitter:description", "twitter:image:alt"):
        assert (head.fields.get(field) or "").strip(), f"empty {field}"
    assert head.fields["og:image:alt"] == head.fields["twitter:image:alt"]
    # The canonical URL and asset path remain local to the actual docs publishing root.
    assert urlsplit(IMAGE).path == "/postprint/share-card-v1.png"
    asset = DOCS / "share-card-v1.png"
    assert asset.resolve().parent == DOCS.resolve()
    data = asset.read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "not PNG"
    pos, kinds = 8, []
    while pos < len(data):
        assert pos + 12 <= len(data), "truncated PNG chunk"
        length, kind = struct.unpack_from(">I4s", data, pos)
        end = pos + 12 + length
        assert end <= len(data), "truncated PNG payload"
        content = data[pos + 8:end - 4]
        crc, = struct.unpack_from(">I", data, end - 4)
        assert zlib.crc32(kind + content) == crc, f"bad PNG CRC: {kind!r}"
        kinds.append(kind)
        if kind == b"IHDR":
            assert len(kinds) == 1 and length == 13
            assert struct.unpack_from(">II", content) == (1200, 630)
        pos = end
        if kind == b"IEND":
            assert length == 0 and pos == len(data)
            break
    assert kinds and kinds[0] == b"IHDR" and b"IDAT" in kinds and kinds[-1] == b"IEND"
    print("PASS: static OG/X metadata, canonical asset, PNG format, 1200x630 and chunk CRCs")

if __name__ == "__main__":
    validate()
