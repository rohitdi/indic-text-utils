"""Rule-based transliteration between Roman (ITRANS-style) and Kannada / Devanagari."""

# Devanagari (Hindi) mappings
_HI_VOWELS = {
    "\u0905": "a", "\u0906": "aa", "\u0907": "i", "\u0908": "ee", "\u0909": "u", "\u090a": "oo",
    "\u090b": "ri", "\u090c": "li", "\u090d": "e", "\u090f": "e", "\u0910": "ai",
    "\u0911": "o", "\u0913": "o", "\u0914": "au", "\u0960": "ri", "\u0961": "li",
    "\u0972": "e",
}
_HI_MATRAS = {
    "\u093e": "aa", "\u093f": "i", "\u0940": "ee", "\u0941": "u", "\u0942": "oo",
    "\u0943": "ri", "\u0944": "ri", "\u0945": "e", "\u0947": "e", "\u0948": "ai",
    "\u0949": "o", "\u094b": "o", "\u094c": "au", "\u0962": "li", "\u0963": "li",
}
_HI_CONSONANTS = {
    "\u0915": "k", "\u0916": "kh", "\u0917": "g", "\u0918": "gh", "\u0919": "ng",
    "\u091a": "ch", "\u091b": "chh", "\u091c": "j", "\u091d": "jh", "\u091e": "ny",
    "\u091f": "t", "\u0920": "th", "\u0921": "d", "\u0922": "dh", "\u0923": "n",
    "\u0924": "t", "\u0925": "th", "\u0926": "d", "\u0927": "dh", "\u0928": "n",
    "\u092a": "p", "\u092b": "ph", "\u092c": "b", "\u092d": "bh", "\u092e": "m",
    "\u092f": "y", "\u0930": "r", "\u0932": "l", "\u0933": "l", "\u0935": "v",
    "\u0936": "sh", "\u0937": "sh", "\u0938": "s", "\u0939": "h",
    # Precomposed nukta forms (NFC composes the consonant + \u093c into these).
    "\u0958": "q", "\u0959": "kh", "\u095a": "g", "\u095b": "z", "\u095c": "r",
    "\u095d": "rh", "\u095e": "f", "\u095f": "y",
}
# Signs, marks and symbols: an empty value is dropped from the Roman output.
_HI_SIGNS = {
    "\u0901": "n", "\u0902": "n", "\u0903": "h", "\u093c": "",
    "\u093d": "",  # avagraha
    "\u0950": "om",
    "\u0951": "", "\u0952": "", "\u0953": "", "\u0954": "",  # Vedic accents
    "\u0965": "..",  # double danda
    "\u200c": "", "\u200d": "",  # ZWNJ, ZWJ
}
_HI_VIRAMA = "\u094d"

# Kannada mappings
_KN_VOWELS = {
    "\u0c85": "a", "\u0c86": "aa", "\u0c87": "i", "\u0c88": "ee", "\u0c89": "u", "\u0c8a": "oo",
    "\u0c8b": "ri", "\u0c8e": "e", "\u0c8f": "ee", "\u0c90": "ai", "\u0c92": "o", "\u0c93": "oo", "\u0c94": "au",
}
_KN_MATRAS = {
    "\u0cbe": "aa", "\u0cbf": "i", "\u0cc0": "ee", "\u0cc1": "u", "\u0cc2": "oo",
    "\u0cc3": "ri", "\u0cc6": "e", "\u0cc7": "ee", "\u0cc8": "ai", "\u0cca": "o", "\u0ccb": "oo", "\u0ccc": "au",
}
_KN_CONSONANTS = {
    "\u0c95": "k", "\u0c96": "kh", "\u0c97": "g", "\u0c98": "gh", "\u0c99": "ng",
    "\u0c9a": "ch", "\u0c9b": "chh", "\u0c9c": "j", "\u0c9d": "jh", "\u0c9e": "ny",
    "\u0c9f": "t", "\u0ca0": "th", "\u0ca1": "d", "\u0ca2": "dh", "\u0ca3": "n",
    "\u0ca4": "t", "\u0ca5": "th", "\u0ca6": "d", "\u0ca7": "dh", "\u0ca8": "n",
    "\u0caa": "p", "\u0cab": "ph", "\u0cac": "b", "\u0cad": "bh", "\u0cae": "m",
    "\u0caf": "y", "\u0cb0": "r", "\u0cb2": "l", "\u0cb5": "v", "\u0cb6": "sh",
    "\u0cb7": "sh", "\u0cb8": "s", "\u0cb9": "h", "\u0cb3": "l",
}
_KN_SIGNS = {"\u0c82": "m", "\u0c83": "h"}
_KN_VIRAMA = "\u0ccd"

_DIGIT_TRANS = str.maketrans(
    "०१२३४५६७८९" + "೦೧೨೩೪೫೬೭೮೯",
    "0123456789" * 2,
)

# Reverse Roman -> Indic tables (longest tokens first)
_ROMAN_VOWELS_KN = [
    ("aa", "\u0c86", "\u0cbe"), ("ee", "\u0c88", "\u0cc0"), ("ii", "\u0c88", "\u0cc0"),
    ("oo", "\u0c8a", "\u0cc2"), ("uu", "\u0c8a", "\u0cc2"), ("ai", "\u0c90", "\u0cc8"),
    ("au", "\u0c94", "\u0ccc"), ("a", "\u0c85", ""), ("i", "\u0c87", "\u0cbf"),
    ("u", "\u0c89", "\u0cc1"), ("e", "\u0c8e", "\u0cc6"), ("o", "\u0c92", "\u0cca"),
]
_ROMAN_CONSONANTS_KN = [
    ("chh", "\u0c9b"), ("kh", "\u0c96"), ("gh", "\u0c98"), ("ng", "\u0c99"),
    ("ch", "\u0c9a"), ("jh", "\u0c9d"), ("ny", "\u0c9e"), ("th", "\u0ca5"),
    ("dh", "\u0ca7"), ("ph", "\u0cab"), ("bh", "\u0cad"), ("sh", "\u0cb6"),
    ("k", "\u0c95"), ("g", "\u0c97"), ("c", "\u0c9a"), ("j", "\u0c9c"),
    ("t", "\u0ca4"), ("d", "\u0ca6"), ("n", "\u0ca8"), ("p", "\u0caa"),
    ("b", "\u0cac"), ("m", "\u0cae"), ("y", "\u0caf"), ("r", "\u0cb0"),
    ("l", "\u0cb2"), ("v", "\u0cb5"), ("w", "\u0cb5"), ("s", "\u0cb8"), ("h", "\u0cb9"),
]

_ROMAN_VOWELS_HI = [
    ("aa", "\u0906", "\u093e"), ("ee", "\u0908", "\u0940"), ("ii", "\u0908", "\u0940"),
    ("oo", "\u090a", "\u0942"), ("uu", "\u090a", "\u0942"), ("ai", "\u0910", "\u0948"),
    ("au", "\u0914", "\u094c"), ("a", "\u0905", ""), ("i", "\u0907", "\u093f"),
    ("u", "\u0909", "\u0941"), ("e", "\u090f", "\u0947"), ("o", "\u0913", "\u094b"),
]
_ROMAN_CONSONANTS_HI = [
    ("chh", "\u091b"), ("kh", "\u0916"), ("gh", "\u0918"), ("ng", "\u0919"),
    ("ch", "\u091a"), ("jh", "\u091d"), ("ny", "\u091e"), ("th", "\u0925"),
    ("dh", "\u0927"), ("ph", "\u092b"), ("bh", "\u092d"), ("sh", "\u0936"),
    ("k", "\u0915"), ("g", "\u0917"), ("c", "\u091a"), ("j", "\u091c"),
    ("t", "\u0924"), ("d", "\u0926"), ("n", "\u0928"), ("p", "\u092a"),
    ("b", "\u092c"), ("m", "\u092e"), ("y", "\u092f"), ("r", "\u0930"),
    ("l", "\u0932"), ("v", "\u0935"), ("w", "\u0935"), ("s", "\u0938"), ("h", "\u0939"),
]


def to_roman(text: str) -> str:
    """Transliterate Kannada or Devanagari (Hindi) script to readable Roman script."""
    normalized = text.translate(_DIGIT_TRANS)
    out: list[str] = []
    i = 0
    n = len(normalized)

    while i < n:
        ch = normalized[i]
        if ch in _HI_CONSONANTS or ch in _KN_CONSONANTS:
            is_hi = ch in _HI_CONSONANTS
            base = _HI_CONSONANTS[ch] if is_hi else _KN_CONSONANTS[ch]
            matras = _HI_MATRAS if is_hi else _KN_MATRAS
            virama = _HI_VIRAMA if is_hi else _KN_VIRAMA
            nxt = normalized[i + 1] if i + 1 < n else ""
            if nxt == virama:
                out.append(base)
                i += 2
            elif nxt in matras:
                out.append(base + matras[nxt])
                i += 2
            else:
                # Word-final schwa deletion in Hindi (keep inherent 'a' in Kannada)
                word_end = i + 1 == n or normalized[i + 1].isspace() or normalized[i + 1] in ".,!?;:।"
                out.append(base if (is_hi and word_end) else base + "a")
                i += 1
        elif ch in _HI_VOWELS:
            out.append(_HI_VOWELS[ch])
            i += 1
        elif ch in _KN_VOWELS:
            out.append(_KN_VOWELS[ch])
            i += 1
        elif ch in _HI_SIGNS:
            out.append(_HI_SIGNS[ch])
            i += 1
        elif ch in _KN_SIGNS:
            out.append(_KN_SIGNS[ch])
            i += 1
        elif ch == "\u0964":
            out.append(".")
            i += 1
        else:
            out.append(ch)
            i += 1

    return "".join(out)


def from_roman(text: str, lang: str = "kn") -> str:
    """Approximate Roman-to-Kannada ('kn') or Roman-to-Hindi ('hi') transliteration."""
    if lang not in ("kn", "hi"):
        raise ValueError("Unsupported language. Use 'kn' (Kannada) or 'hi' (Hindi).")

    vowels = _ROMAN_VOWELS_KN if lang == "kn" else _ROMAN_VOWELS_HI
    consonants = _ROMAN_CONSONANTS_KN if lang == "kn" else _ROMAN_CONSONANTS_HI
    virama = _KN_VIRAMA if lang == "kn" else _HI_VIRAMA

    s = text.lower()
    out: list[str] = []
    i = 0
    n = len(s)

    while i < n:
        matched = False
        for rom, cons in consonants:
            if s.startswith(rom, i):
                out.append(cons)
                i += len(rom)
                # Check if a vowel follows; if another consonant follows, add virama
                vowel_hit = False
                for v_rom, _, matra in vowels:
                    if s.startswith(v_rom, i):
                        if matra:
                            out.append(matra)
                        i += len(v_rom)
                        vowel_hit = True
                        break
                if not vowel_hit and i < n and s[i].isalpha():
                    out.append(virama)
                matched = True
                break
        if matched:
            continue

        for v_rom, indep, _ in vowels:
            if s.startswith(v_rom, i):
                out.append(indep)
                i += len(v_rom)
                matched = True
                break
        if matched:
            continue

        out.append(s[i])
        i += 1

    return "".join(out)
