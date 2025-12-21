import json
from dataclasses import dataclass
from typing import Dict, Any
from datetime import datetime
import logging

logger: logging.Logger = logging.getLogger(__name__)

from configs.constants import EventTypes

@dataclass
class DbEvent:
    id: int
    csv_data_id: int
    event_type: EventTypes
    data: Dict[str, Any]
    produced: bool
    created_at: datetime

    @classmethod
    def from_db_record(cls, record: tuple) -> 'DbEvent':
        try:
            (id,
            csv_data_id,
            event_type,
            data,
            produced,
            created_at) = record
        except ValueError:
            logger.error(f"Invalid DB record format: {record}")
            raise
            
        parsed_payload: dict = dict()
        if data:
            try:
                parsed_payload = json.loads(data)
                logger.info(f"JSON payload parsed for csv_data_id={csv_data_id}")
            except (json.JSONDecodeError, TypeError):
                logger.warning(f"Failed to parse JSON payload for csv_data_id={csv_data_id}")

        logger.info(f"DbEvent created: id={id}, csv_data_id={csv_data_id}, event_type={event_type}")
        return cls(
            id=id,
            csv_data_id=csv_data_id or '',
            event_type = event_type or '',
            data = parsed_payload,
            produced = bool(produced),
            created_at = created_at or datetime.now()
        )   

    def to_dict(self) -> Dict[str, Any]:
        logger.info(f"Serializing DbEvent id={self.id}")
        return {
            'id': self.id,
            'csv_data_id': self.csv_data_id,
            'event_type': self.event_type,
            'data': self.data,
            'produced': self.produced,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
