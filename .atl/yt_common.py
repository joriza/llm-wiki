# -*- coding: utf-8 -*-
"""Shared helpers for YouTube ingestion scripts (.atl)."""
import re
import unicodedata


def slugify(title):
    t = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")[:80]


def fmt_ts(seconds):
    s = int(round(seconds))
    return f"{s // 60:02d}:{s % 60:02d}"


def blockify(snippets):
    """Group transcript snippets (objects with .start/.text) into [mm:ss] blocks."""
    blocks = []
    buf = []
    buf_start = None
    buf_len = 0

    def flush():
        nonlocal buf, buf_start, buf_len
        if buf:
            text = " ".join(x.strip() for x in buf if x.strip())
            text = re.sub(r"\s+", " ", text)
            if text:
                blocks.append((buf_start, text))
            buf = []
            buf_start = None
            buf_len = 0

    for sn in snippets:
        start = sn.start
        text = sn.text.replace("\n", " ").strip()
        if not text:
            continue
        if buf_start is None:
            buf_start = start
        buf.append(text)
        buf_len += len(text) + 1
        ends_sentence = bool(re.search(r"[.!?…»\"\)]$", text))
        if (buf_len >= 220 and ends_sentence) or buf_len >= 480:
            flush()
    flush()
    return blocks
