# Qraft

A customizable QR code generator built with Python.

## Features

- Generate QR codes from URLs and text.
- Customize foreground and background colors.
- Add logos to QR codes.
- Choose different QR module styles.
- Configure error correction levels.
- Interactive CLI.
- Export QR codes as PNG images.

## Installation

```bash
git clone YOUR_REPOSITORY_URL
cd qraft

python -m venv .venv
pip install -e ".[dev]"
```

## Usage

```bash
qraft create "https://github.com"
qraft interactive
```

## Technologies
- Python
- qrcode
- Pillow
- Typer
- Rich
- Pytest

## License
MIT