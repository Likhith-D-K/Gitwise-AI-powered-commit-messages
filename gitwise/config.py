import os
import toml
from pathlib import Path

DEFAULT_CONFIG = {
    "defaults": {
        "style": "conventional",
        "provider": "openai",
        "auto_copy": True,
    },
    "openai": {
        "model": "gpt-4o-mini",
    },
    "anthropic": {
        "model": "claude-3-haiku-20240307",
    },
    "ollama": {
        "model": "llama3",
        "host": "http://localhost:11434",
    },
}

CONFIG_PATH = Path.home() / ".gitwise.toml"

def load_config():
    config = DEFAULT_CONFIG.copy()
    
    if CONFIG_PATH.exists():
        try:
            user_config = toml.load(CONFIG_PATH)
            # Deep merge simple config
            for key, value in user_config.items():
                if isinstance(value, dict) and key in config:
                    config[key].update(value)
                else:
                    config[key] = value
        except Exception:
            pass
            
    return config

def get_api_key(provider):
    if provider == "openai":
        return os.getenv("OPENAI_API_KEY")
    elif provider == "anthropic":
        return os.getenv("ANTHROPIC_API_KEY")
    return None
