import os 
import logging
from typing import Dict, Any

class BaseConfigs:
    BASE_DATABASE_CONFIGS: Dict[str, Any] = {
        "db_host": None,
        "db_port": None,
        "db_name": None,
        "db_username": None,
        "db_password": None,
        "es_host": None,
        "es_port": None,
        "es_index": None
    }

    def __init__(self):
        self.logger: logging.Logger = logging.getLogger(__name__)
        self.configs: Dict[str, Any] = self.BASE_DATABASE_CONFIGS
        self.host: str = self.configs['db_host'] if self.configs['db_host'] else os.getenv("DB_HOST", 'localhost')
        self.port: int = int(self.configs['db_port']) if self.configs['db_port'] else os.getenv("DB_PORT", 3306)
        self.database: str = self.configs['db_name'] if self.configs['db_name'] else os.getenv("DB_NAME", 'test')
        self.username: str = self.configs['db_username'] if self.configs['db_username'] else os.getenv("DB_USERNAME", None)
        self.password: str = self.configs['db_password'] if self.configs['db_password'] else os.getenv("DB_PASSWORD", None)

        self.es_host: str = self.configs['es_host'] if self.configs['es_host'] else os.getenv("ES_HOST", 'localhost')
        self.es_port: int = int(self.configs['es_port']) if self.configs['es_port'] else os.getenv("ES_PORT", 9200)
        self.es_index: str = self.configs['es_index'] if self.configs['es_index'] else os.getenv("ES_INDEX", 'test')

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

    def dict_elasticsearch_config(self) -> Dict[str, Any]:
        return {
            'host': self.es_host,
            'port': self.es_port,
            'index': self.es_index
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

