import pytest
from gitwise.config import DEFAULT_CONFIG, load_config

def test_default_config():
    config = load_config()
    assert config["defaults"]["style"] == "conventional"
    assert config["defaults"]["provider"] == "openai"
    assert "openai" in config
    assert "anthropic" in config
    assert "ollama" in config
