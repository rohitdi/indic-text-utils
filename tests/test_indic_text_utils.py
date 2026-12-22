"""Tests for indic-text-utils with real Kannada and Hindi examples."""

import json
import unicodedata
from pathlib import Path

from indic_text_utils.cli import main
from indic_text_utils.demo import run_transform
from indic_text_utils.normalize import normalize_indic_text
from indic_text_utils.numbers import (
    format_indian_number,
    from_indic_digits,
    number_to_indian_words,
    to_indic_digits,
)
from indic_text_utils.transliterate import from_roman, to_roman

SAMPLES_PATH = Path(__file__).resolve().parents[1] / "examples" / "sample_phrases.json"


def _devanagari_samples():
    samples = json.loads(SAMPLES_PATH.read_text(encoding="utf-8"))
    return samples["marathi"] + samples["sanskrit"]


def test_to_roman_kannada_and_hindi_examples():
    assert to_roman("ನಮಸ್ಕಾರ") == "namaskaara"
    assert to_roman("ಬೆಳಗಾವಿ") == "belagaavi"
    assert to_roman("ಕರ್ನಾಟಕ") == "karnaataka"
    assert to_roman("नमस्ते") == "namaste"
    assert to_roman("भारत") == "bhaarat"


def test_from_roman_kannada_and_hindi():
    kn = from_roman("namaskaara", lang="kn")
    assert kn == "ನಮಸ್ಕಾರ"
    hi = from_roman("namaste", lang="hi")
    assert hi == "नमस्ते"


def test_indian_number_formatting_and_words():
    assert format_indian_number(12345678) == "1,23,45,678"
    assert format_indian_number(125000) == "1,25,000"
    assert number_to_indian_words(0) == "zero"
    assert number_to_indian_words(125000) == "one lakh twenty five thousand"
    assert number_to_indian_words(10500000) == "one crore five lakh"
    assert "ಲಕ್ಷ" in number_to_indian_words(250000, lang="kn")
    assert "लाख" in number_to_indian_words(250000, lang="hi")


def test_normalization_and_indic_digits():
    nfd = unicodedata.normalize("NFD", "नमस्ते   २०२६ ।")
    cleaned = normalize_indic_text(nfd)
    assert cleaned == "नमस्ते 2026।"
    assert to_indic_digits("2026", "kn") == "೨೦೨೬"
    assert to_indic_digits("2026", "hi") == "२०२६"


def test_cli_and_demo_transform(capsys):
    assert main(["num-words", "125000"]) == 0
    assert capsys.readouterr().out.strip() == "one lakh twenty five thousand"

    assert main(["format-num", "12345678"]) == 0
    assert capsys.readouterr().out.strip() == "1,23,45,678"

    assert run_transform("to_roman", "ಬೆಳಗಾವಿ") == "belagaavi"


def test_marathi_and_sanskrit_fixtures_are_devanagari():
    samples = json.loads(SAMPLES_PATH.read_text(encoding="utf-8"))
    for key in ("marathi", "sanskrit"):
        assert samples[key]
        for phrase in samples[key]:
            assert any("\u0900" <= ch <= "\u097f" for ch in phrase), phrase


def test_marathi_and_sanskrit_fixtures_normalize_idempotently():
    for phrase in _devanagari_samples():
        once = normalize_indic_text(phrase)
        assert once == normalize_indic_text(once), phrase
        assert not any(ch in "०१२३४५६७८९" for ch in once), phrase


def test_marathi_normalization_edge_cases():
    assert (
        normalize_indic_text("मुंबई विद्यापीठ,   १२३ पुणे ।")
        == "मुंबई विद्यापीठ, 123 पुणे।"
    )
    assert normalize_indic_text("\u200dनमस्कार\u200c महाराष्ट्र") == "नमस्कार महाराष्ट्र"


def test_devanagari_digits_roundtrip():
    assert to_indic_digits("2026", "hi") == "२०२६"
    assert from_indic_digits("२०२६") == "2026"


def test_marathi_and_sanskrit_fixtures_transliterate_fully():
    # Every Devanagari character in the fixtures has a Roman reading: no raw
    # Devanagari may survive transliteration.
    for phrase in _devanagari_samples():
        roman = to_roman(phrase)
        assert not any("\u0900" <= ch <= "\u097f" for ch in roman), (phrase, roman)

