import configparser
import importlib.resources as pkg_resources

class ConfigManager:
    """Handles reading configuration settings from pipeline.cfg safely."""

    def __init__(self):
        self.config = configparser.ConfigParser()
        self._load_config()

    def _load_config(self):
        """Load configuration file using importlib.resources for safe packaging."""
        try:
            with pkg_resources.files(__package__).joinpath('pipeline.cfg').open('r') as cfg_file:
                self.config.read_file(cfg_file)
        except FileNotFoundError:
            raise FileNotFoundError("pipeline.cfg not found. Ensure it exists in the omnicart_pipeline package.")

    def get_base_url(self):
        """Return the base API URL from config file."""
        return self.config.get('DEFAULT', 'base_url', fallback='https://fakestoreapi.com')

    def get_pagination_limit(self):
        """Return pagination limit from config file."""
        return self.config.getint('DEFAULT', 'pagination_limit', fallback=5)
