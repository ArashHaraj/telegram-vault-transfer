import typer

app = typer.Typer()


@app.command()
def main() -> None:
    """Entry point for the Telegram Vault Transfer CLI."""
    typer.echo("Telegram Vault Transfer — CLI initialized successfully.")


if __name__ == "__main__":
    app()
