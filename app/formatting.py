from collections.abc import Iterable, Iterator
from html import unescape
import re


def clip(text: str, limit: int) -> str:
    return text if len(text) <= limit else text[:limit - 1] + "…"


def html_pages(lines: Iterable[str], limit: int = 4000) -> Iterator[str]:
    """Pack complete HTML lines within Telegram's formatted-text limit."""
    page = []
    size = 0
    for line in lines:
        plain = unescape(re.sub(r"<[^>]+>", "", line))
        length = len(plain.encode("utf-16-le")) // 2
        if length > limit:
            continue
        if page and size + 1 + length > limit:
            yield "\n".join(page)
            page = []
            size = 0
        size += length + bool(page)
        page.append(line)
    if page:
        yield "\n".join(page)
