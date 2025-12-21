from strenum import StrEnum
from enum import auto, Enum

class AppEnv(StrEnum):
    LOCAL=auto()
    DEV=auto()
    PROD=auto()


class EventTypes(str, Enum):
    INSERT='insert'
    UPDATE='update'
    DELETE='delete'