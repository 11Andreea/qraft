import typer

from pathlib import Path
from rich.console import Console
from rich.panel import Panel
from rich import print

from qraft.generator import generate_qr

app = typer.Typer(
    name="qraft",
    help="A customizable QR code generator.",
    no_args_is_help=True,
)

console = Console()


@app.command()
def create(
    data: str = typer.Argument(
        ...,
        help="Text or URL to encode.",
    ),
    output: Path = typer.Option(
        Path("output/qr.png"),
        "--output",
        "-o",
        help="Output image path.",
    ),
    foreground: str = typer.Option(
        "#000000",
        "--color",
        "-c",
        help="QR foreground color.",
    ),
    background: str = typer.Option(
        "#FFFFFF",
        "--background",
        "-b",
        help="QR background color.",
    ),
    box_size: int = typer.Option(
        10,
        "--size",
        "-s",
        min=1,
        help="QR module size.",
    ),
    border: int = typer.Option(
        4,
        "--border",
        min=4,
        help="QR border width.",
    ),
    correction: str = typer.Option(
        "H",
        "--correction",
        "-e",
        help="Error correction: L, M, Q or H.",
    ),
    style: str = typer.Option(
        "square",
        "--style",
        help="QR style: square, rounded or circle.",
    ),
    logo: Path | None = typer.Option(
        None,
        "--logo",
        help="Optional center logo.",
        exists=True,
        dir_okay=False,
        readable=True,
    ),
):
    """Generate a customizable QR code."""

    try:
        result = generate_qr(
            data=data,
            output=str(output),
            foreground=foreground,
            background=background,
            box_size=box_size,
            border=border,
            error_correction=correction.upper(),
            style=style.lower(),
            logo=str(logo) if logo else None,
        )

        console.print(
            Panel(
                f"[bold green]QR code generated successfully![/bold green]\n\n"
                f"Saved to: [cyan]{result}[/cyan]",
                title="Qraft",
                border_style="green",
            )
        )

    except (ValueError, FileNotFoundError) as error:
        console.print(f"[bold red]Error:[/bold red] {error}")
        raise typer.Exit(code=1)


@app.command()
def interactive():
    """Generate a QR code using interactive prompts."""

    console.print(
        Panel(
            "[bold cyan]Welcome to Qraft![/bold cyan]\n"
            "Create your own customizable QR code.",
            border_style="cyan",
        )
    )

    data = typer.prompt("Enter your URL or text")

    foreground = typer.prompt(
        "Foreground color",
        default="#000000",
    )

    background = typer.prompt(
        "Background color",
        default="#FFFFFF",
    )

    style = typer.prompt(
        "Style (square/rounded/circle)",
        default="square",
    )

    correction = typer.prompt(
        "Error correction (L/M/Q/H)",
        default="H",
    )

    output = typer.prompt(
        "Output path",
        default="output/qr.png",
    )

    logo = typer.prompt(
        "Logo path (leave empty to skip)",
        default="",
    )

    try:
        result = generate_qr(
            data=data,
            output=output,
            foreground=foreground,
            background=background,
            style=style.lower(),
            error_correction=correction.upper(),
            logo=logo or None,
        )

        console.print(
            f"\n[bold green]Success![/bold green] QR saved to {result}"
        )

    except (ValueError, FileNotFoundError) as error:
        console.print(f"[bold red]Error:[/bold red] {error}")
        raise typer.Exit(code=1)