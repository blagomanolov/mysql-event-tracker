import os

from typing import Type, Dict
from configs.constants import AppEnv
from configs.config import BaseConfigs, LocalConfigs, DevConfigs, ProdConfigs


class EnvConfigs:
    ENV_CONFIG_MAP: Dict[AppEnv, Type[BaseConfigs]] = {
    AppEnv.LOCAL: LocalConfigs,
    AppEnv.DEV: DevConfigs,
    AppEnv.PROD: ProdConfigs, 
    }

    def __init__(self):
        self.env_var: str = os.getenv("APP_ENV", None)
        self.configs: Type[BaseConfigs] = self._get_configs_from_env()

    def _get_configs_from_env(self) -> BaseConfigs:
        try:
            app_env = AppEnv(self.env_var)
        except ValueError:
            raise ValueError(f"Invalid {self.env_var=}. Allowed values: {[e.value for e in AppEnv]}")
        
        config_class: Type[BaseConfigs] = self.ENV_CONFIG_MAP[app_env]
        return config_class()