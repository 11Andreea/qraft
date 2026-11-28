import qrcode

from pathlib import Path
from PIL import Image, ImageColor

from qrcode.constants import (
    ERROR_CORRECT_L,
    ERROR_CORRECT_M,
    ERROR_CORRECT_Q,
    ERROR_CORRECT_H,
)

from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.colormasks import SolidFillColorMask
from qrcode.image.styles.moduledrawers import (
    SquareModuleDrawer,
    RoundedModuleDrawer,
    CircleModuleDrawer,
)


ERROR_LEVELS = {
    "L": ERROR_CORRECT_L,
    "M": ERROR_CORRECT_M,
    "Q": ERROR_CORRECT_Q,
    "H": ERROR_CORRECT_H,
}

MODULE_STYLES = {
    "square": SquareModuleDrawer,
    "rounded": RoundedModuleDrawer,
    "circle": CircleModuleDrawer,
}


def generate_qr(
    data: str,
    output: str = "output/qr.png",
    foreground: str = "#000000",
    background: str = "#FFFFFF",
    box_size: int = 10,
    border: int = 4,
    error_correction: str = "H",
    style: str = "square",
    logo: str | None = None,
):
    """
    Generate a customizable QR code.

    Args:
        data: Text or URL to encode.
        output: Output image path.
        foreground: QR foreground color.
        background: QR background color.
        box_size: Size of each QR module.
        border: QR border width.
        error_correction: L, M, Q or H.
        style: square, rounded or circle.
        logo: Optional path to a center logo.
    """

    if not data.strip():
        raise ValueError("QR content cannot be empty.")

    if error_correction not in ERROR_LEVELS:
        raise ValueError("Invalid error correction level.")

    if style not in MODULE_STYLES:
        raise ValueError("Invalid QR style.")

    if box_size < 1:
        raise ValueError("Box size must be positive.")

    if border < 4:
        raise ValueError("Border should be at least 4 modules.")

    qr = qrcode.QRCode(
        version=None,
        error_correction=ERROR_LEVELS[error_correction],
        box_size=box_size,
        border=border,
    )

    qr.add_data(data)
    qr.make(fit=True)

    image = qr.make_image(
        image_factory=StyledPilImage,
        module_drawer=MODULE_STYLES[style](),
        color_mask=SolidFillColorMask(
            front_color=ImageColor.getrgb(foreground),
            back_color=ImageColor.getrgb(background),
        ),
    )

    image = image.convert("RGB")

    if logo:
        image = add_logo(image, logo)

    output_path = Path(output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    image.save(output_path)

    return output_path


def add_logo(image: Image.Image, logo_path: str) -> Image.Image:
    """Add a small logo in the center of the QR code."""

    logo_file = Path(logo_path)

    if not logo_file.is_file():
        raise FileNotFoundError(f"Logo not found: {logo_path}")

    logo = Image.open(logo_file).convert("RGBA")

    qr_width, qr_height = image.size

    # Keep the logo relatively small for scan reliability.
    max_size = int(min(qr_width, qr_height) * 0.18)

    logo.thumbnail((max_size, max_size), Image.Resampling.LANCZOS)

    # Add a white background behind the logo.
    padding = max(8, int(max_size * 0.12))

    logo_background = Image.new(
        "RGB",
        (logo.width + padding * 2, logo.height + padding * 2),
        "white",
    )

    logo_background.paste(
        logo,
        (padding, padding),
        logo,
    )

    position = (
        (qr_width - logo_background.width) // 2,
        (qr_height - logo_background.height) // 2,
    )

    image.paste(logo_background, position)

    return image