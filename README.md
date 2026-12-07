# indic-text-utils

Zero-dependency Python library, CLI, and tiny web demo for Kannada and Hindi transliteration, Indian numbering words (`lakh`/`crore`), and Unicode text normalization.

## Features

- **Rule-based transliteration (`to_roman`, `from_roman`):** Supports Kannada (`kn`) and Devanagari/Hindi (`hi`) script to/from Roman ITRANS-style spelling. *(Approximate rule-based mapping; irregular loanwords and aspirated/retroflex distinctions are simplified.)*
- **Indian numbering system:** Comma grouping (`1,23,45,678`), Indian words (`lakh`, `crore`) in English, Kannada, and Hindi, and Indic digit conversion (`೦-೯`, `०-९`).
- **Text normalization:** NFC normalization, whitespace/zero-width edge cleanup, and digit standardization.
- Includes both a CLI (`indic-text`) and a stdlib web playground (`indic-text demo`).

![indic-text-utils demo](docs/demo.svg)

## Install

```bash
cd projects/indic-text-utils
python -m venv .venv
# On Windows: .venv\Scripts\activate
# On macOS/Linux: source .venv/bin/activate
pip install -e ".[dev]"
```

## Usage

```bash
indic-text to-roman "ನಮಸ್ಕಾರ ಬೆಳಗಾವಿ"
indic-text from-roman "namaskaara" --lang kn
indic-text num-words 12345678
indic-text format-num 12345678
indic-text normalize "नमस्ते   २०२६ ।"
indic-text demo --port 8080
```

Sample output:

```text
namaskaara belagaavi
ನಮಸ್ಕಾರ
one crore twenty three lakh forty five thousand six hundred seventy eight
1,23,45,678
नमस्ते 2026।
```

## Running tests

```bash
pytest -q
```

## Contributing

Contributions are welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) for setup and commit guidelines.

### Good first issues

1. Add distinct retroflex vs dental Roman markers (`T`/`D` vs `t`/`d`) in `transliterate.py` for lossless ITRANS round-trips.
2. Add full native Kannada and Hindi number-word tables for numbers 1–99 in `numbers.py`.
3. Add Marathi / Sanskrit Devanagari edge-case fixtures to `examples/sample_phrases.json`.

## Roadmap

- [ ] Optional ISO-15919 diacritic output mode (`ā`, `ī`, `ū`)
- [ ] Word-level script detector (`detect_script`)
- [ ] PyPI package publish workflow
