"""Indian numbering system formatting, words (en/kn/hi), and digit conversion."""

_ONES_EN = [
    "", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine",
    "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen",
    "seventeen", "eighteen", "nineteen",
]
_TENS_EN = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]

_UNITS = {
    "en": ("crore", "lakh", "thousand", "hundred", "zero", "minus"),
    "kn": ("ಕೋಟಿ", "ಲಕ್ಷ", "ಸಾವಿರ", "ನೂರು", "ಸೊನ್ನೆ", "ಮೈನಸ್"),
    "hi": ("करोड़", "लाख", "हज़ार", "सौ", "शून्य", "ऋण"),
}

_KN_DIGITS = str.maketrans("0123456789", "೦೧೨೩೪೫೬೭೮೯")
_HI_DIGITS = str.maketrans("0123456789", "०१२३४५६७८९")
_TO_ASCII = str.maketrans("೦೧೨೩೪೫೬೭೮೯०१२३४५६७८९", "0123456789" * 2)


def to_indic_digits(text: str, lang: str = "kn") -> str:
    if lang == "kn":
        return text.translate(_KN_DIGITS)
    if lang == "hi":
        return text.translate(_HI_DIGITS)
    raise ValueError("Unsupported language. Use 'kn' or 'hi'.")


def from_indic_digits(text: str) -> str:
    return text.translate(_TO_ASCII)


def format_indian_number(value: int | float) -> str:
    """Format a number with Indian comma grouping (e.g. 1,23,45,678)."""
    neg = value < 0
    s = f"{abs(value)}"
    if "." in s:
        whole, dec = s.split(".", 1)
        dec_part = f".{dec}"
    else:
        whole, dec_part = s, ""

    if len(whole) <= 3:
        grouped = whole
    else:
        last3 = whole[-3:]
        rest = whole[:-3]
        pairs: list[str] = []
        while len(rest) > 2:
            pairs.append(rest[-2:])
            rest = rest[:-2]
        if rest:
            pairs.append(rest)
        grouped = ",".join(reversed(pairs)) + "," + last3

    return ("-" if neg else "") + grouped + dec_part


def _two_digits_en(n: int) -> str:
    if n < 20:
        return _ONES_EN[n]
    t, o = divmod(n, 10)
    return f"{_TENS_EN[t]} {_ONES_EN[o]}".strip()


def _int_to_indian_words_en(n: int) -> str:
    if n == 0:
        return "zero"
    parts: list[str] = []
    crore, n = divmod(n, 10_000_000)
    lakh, n = divmod(n, 100_000)
    thousand, n = divmod(n, 1000)
    hundred, rest = divmod(n, 100)
    if crore:
        parts.append(f"{_int_to_indian_words_en(crore)} crore")
    if lakh:
        parts.append(f"{_two_digits_en(lakh)} lakh")
    if thousand:
        parts.append(f"{_two_digits_en(thousand)} thousand")
    if hundred:
        parts.append(f"{_ONES_EN[hundred]} hundred")
    if rest:
        parts.append(_two_digits_en(rest))
    return " ".join(parts)


def number_to_indian_words(value: int, lang: str = "en") -> str:
    """Convert an integer to Indian numbering system words (en/kn/hi units)."""
    if lang not in _UNITS:
        raise ValueError("Unsupported language. Use 'en', 'kn', or 'hi'.")
    if not isinstance(value, int) or isinstance(value, bool):
        value = int(value)

    u_crore, u_lakh, u_thousand, u_hundred, u_zero, u_minus = _UNITS[lang]
    if value == 0:
        return u_zero

    prefix = f"{u_minus} " if value < 0 else ""
    n = abs(value)
    if lang == "en":
        return prefix + _int_to_indian_words_en(n)

    parts: list[str] = []
    crore, n = divmod(n, 10_000_000)
    lakh, n = divmod(n, 100_000)
    thousand, n = divmod(n, 1000)
    hundred, rest = divmod(n, 100)
    if crore:
        parts.append(f"{crore} {u_crore}")
    if lakh:
        parts.append(f"{lakh} {u_lakh}")
    if thousand:
        parts.append(f"{thousand} {u_thousand}")
    if hundred:
        parts.append(f"{hundred} {u_hundred}")
    if rest:
        parts.append(str(rest))
    return prefix + " ".join(parts)
