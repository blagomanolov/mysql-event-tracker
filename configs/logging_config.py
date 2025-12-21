import logging
import sys
import os
from pathlib import Path

class LoggingConfig:
    def __init__(self):
        self.log_file_dir: Path = Path(os.getenv("LOGGER_DIR", None)) 
        self.log_file_dir.mkdir(exist_ok=True)
        self._setup_logging()
        
    def _setup_logging(self):
        
        formatter: logging.Formatter = logging.Formatter(
            "%(asctime)s - %(name)s [%(levelname)s]: %(message)s"
        )

        console_handler: logging.StreamHandler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(formatter)

        file_handler: logging.FileHandler = logging.FileHandler(self.log_file_dir / 'app.log', mode='a', encoding='utf-8')
        file_handler.setFormatter(formatter)

        logging.basicConfig(
            level=logging.INFO,
            handlers=[console_handler, file_handler],
            force=True
        )
    