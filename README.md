
# Qraft

**A customizable QR code generator built with Python.**

Qraft is a command-line application that allows you to generate QR codes from text, URLs, and other data. It provides customization options for colors, module styles, error correction, and optional logo integration.

The project is designed to offer a simple yet flexible QR code generation experience directly from the terminal.

## Preview

![Qraft CLI demonstration](assets/qraft-demo.png)

## Features

- **Custom data:** Generate QR codes from URLs, text, and other input data.
- **Color customization:** Choose custom foreground and background colors.
- **Multiple styles:** Choose between square, rounded, and circular QR code modules.
- **Error correction:** Configure error correction levels (L, M, Q, H).
- **Logo integration:** Add an image to the center of your QR code.
- **Custom output:** Specify where generated QR codes should be saved.
- **Interactive mode:** Generate QR codes through an interactive terminal interface.


## Gallery

Qraft supports different customization options to create QR codes that match your needs.

| Logo Integration | Custom Colors | Circular Modules |
|:---:|:---:|:---:|
| ![QR code with logo](assets/demo-logo.png) | ![Pink QR code](assets/demo-pink.png) | ![Circular QR code](assets/demo-circle.png) |
| Add a custom logo to your QR code. | Customize foreground and background colors. | Generate QR codes with circular modules. |


## Installation

Qraft is available on PyPI.

```bash
pip install qraft-cli
```

Requirements:
- Python 3.10 or newer.

## Usage

### Generate a QR code

```bash
qraft create "https://github.com"
```

By default, the generated QR code is saved to:

```text
output/qr.png
```

### Customize your QR code

```bash
qraft create "https://github.com" \
    --output github.png \
    --color "#263238" \
    --background "#FFFFFF" \
    --style rounded \
    --correction H
```

### Add a logo

```bash
qraft create "https://github.com" \
    --output github.png \
    --logo path/to/logo.png
```

### Interactive mode

If you prefer an interactive experience, run:

```bash
qraft interactive
```

### Available commands

| Command | Description |
|---|---|
| `qraft create` | Generate a customized QR code |
| `qraft interactive` | Launch interactive mode |
| `qraft --help` | Display available commands and options |

For command-specific options, use:

```bash
qraft create --help
```

## Technology Stack

- **Python** – Core programming language.
- **qrcode** – QR code generation.
- **Pillow** – Image processing and manipulation.
- **Typer** – Command-line interface.
- **Rich** – Terminal output and interactive presentation.
- **pytest** – Automated testing.
- **Ruff** – Code quality and linting.

## Development

To contribute or run the project locally:

1. Clone the repository:

```bash
git clone https://github.com/11Andreea/qraft
cd qraft
```

2. Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows:

```cmd
.venv\Scripts\activate
```

Linux/macOS:

```bash
source .venv/bin/activate
```

3. Install the project with development dependencies:

```bash
python -m pip install -e ".[dev]"
```

4. Run the tests:

```bash
pytest -v
```

5. Run linting:

```bash
ruff check .
```

## CI/CD

Qraft uses GitHub Actions to automate development workflows.

**Continuous Integration (CI):**
- Runs automatically on pushes and pull requests.
- Tests the project across multiple Python versions.
- Executes Ruff to check code quality.
- Runs the automated test suite.

**Continuous Deployment (CD):**
- Automates the package publishing workflow.
- Publishes releases to PyPI through GitHub Actions.

This helps maintain consistency between development, testing, and distribution.

## Project Structure

```text
qraft/
├── .github/
│   └── workflows/
│       ├── tests.yml
│       └── publish.yml
├── src/
│   └── qraft/
│       ├── __init__.py
│       ├── main.py
│       ├── cli.py
│       ├── generator.py
│       └── styling.py
├── tests/
│   └── test_generator.py
├── pyproject.toml
├── README.md
└── LICENSE
```

## Package

Qraft is published on PyPI:

[https://pypi.org/project/qraft-cli/](https://pypi.org/project/qraft-cli/)

Install it using:

```bash
pip install qraft-cli
```

## License

This project is licensed under the MIT License.
