from telegram_vault_transfer.config import get_settings


def test_settings_defaults() -> None:
    settings = get_settings()
    assert settings.debug is False
    assert settings.log_level == "INFO"
