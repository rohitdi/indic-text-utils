"""Unicode normalization and cleanup for Kannada and Hindi text."""

import re
import unicodedata

from .numbers import from_indic_digits

_SPACE_RE = re.compile(r"\s+")
_ZW_EDGE_RE = re.compile(r"(?:^|\s)[\u200c\u200d]+|[\u200c\u200d]+(?=\s|$)")


def normalize_indic_text(text: str, ascii_digits: bool = True) -> str:
    """Apply NFC normalization, trim stray zero-width joiners, collapse spaces, and normalize digits."""
    s = unicodedata.normalize("NFC", text)
    s = _ZW_EDGE_RE.sub(" ", s)
    s = _SPACE_RE.sub(" ", s).strip()
    s = re.sub(r"\s+([।.,!?])", r"\1", s)
    if ascii_digits:
        s = from_indic_digits(s)
    return s
