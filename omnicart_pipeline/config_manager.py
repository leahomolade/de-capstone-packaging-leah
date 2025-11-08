import configparser
from pathlib import Path

class ConfigManager:
    """Handles reading configurations from pipeline.cfg"""

    def __init__(self, config_path=None):
        if config_path is None:
            config_path = Path(__file__).parent / "pipeline.cfg"
        self.config_path = config_path
        self.config = configparser.ConfigParser()
        self._load_config()

    def _load_config(self):
        if not self.config_path.exists():
            raise FileNotFoundError(f"Configuration file not found at {self.config_path}")
        self.config.read(self.config_path)

    def get(self, section, key, fallback=None):
        return self.config.get(section, key, fallback=fallback)
