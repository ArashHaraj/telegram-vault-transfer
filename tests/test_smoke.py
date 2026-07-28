from telegram_vault_transfer import __version__


def test_smoke_import_package() -> None:
    assert __version__ == "0.1.0"
