import os 
import logging
from typing import Dict, Any

class BaseConfigs:
    BASE_DATABASE_CONFIGS: Dict[str, Any] = {
        "db_host": None,
        "db_port": None,
        "db_name": None,
        "db_username": None,
        "db_password": None
    }

    def __init__(self):
        self.logger: logging.Logger = logging.getLogger(__name__)
        self.configs: Dict[str, Any] = self.BASE_DATABASE_CONFIGS
        self.host: str = self.configs['db_host'] if self.configs['db_host'] else os.getenv("DB_HOST", 'localhost')
        self.port: int = int(self.configs['db_port']) if self.configs['db_port'] else os.getenv("DB_PORT", 3306)
        self.database: str = self.configs['db_name'] if self.configs['db_name'] else os.getenv("DB_NAME", 'test')
        self.username: str = self.configs['db_username'] if self.configs['db_username'] else os.getenv("DB_USERNAME", None)
        self.password: str = self.configs['db_password'] if self.configs['db_password'] else os.getenv("DB_PASSWORD", None)
    
    def get_connection_string(self) -> str:
        return f"mysql://{self.username}:{self.password}@{self.host}:{self.port}/{self.database}"


    def dict_credentials(self) -> Dict[str, Any]:
        return {
            'host': self.host,
            'port': self.port,
            'database': self.database,
            'username': self.username,
            'password': self.password
        }

class LocalConfigs(BaseConfigs):
    def __init__(self):
        super().__init__()
    
class DevConfigs(BaseConfigs):
    def __init__(self):
        super().__init__()

class ProdConfigs(BaseConfigs):
    def __init__(self):
        super().__init__()

