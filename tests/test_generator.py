from pathlib import Path

from PIL import Image

from qraft.generator import generate_qr


def test_generate_qr(tmp_path):
    output = tmp_path / "test_qr.png"

    result = generate_qr(
        data="https://github.com",
        output=str(output),
    )

    assert result.exists()
    assert result.suffix == ".png"

    image = Image.open(result)

    assert image.format == "PNG"
    assert image.width > 0
    assert image.height > 0


def test_generate_custom_qr(tmp_path):
    output = tmp_path / "custom.png"

    generate_qr(
        data="Hello Qraft!",
        output=str(output),
        foreground="#263238",
        background="#FFFFFF",
        style="rounded",
        error_correction="H",
    )

    assert output.exists()


def test_empty_input(tmp_path):
    output = tmp_path / "empty.png"

    try:
        generate_qr(
            data="",
            output=str(output),
        )
        assert False, "Expected ValueError"

    except ValueError:
        assert not output.exists()