import logging
import time
import json
from typing import List
from queue import Queue

from lib.event import DbEvent
from lib.database.database import DatabaseConnection
from lib.database.named_queries import NamedQeries

logger: logging.Logger = logging.getLogger(__name__)

class EventProducer:
    def __init__(self, db_connection: DatabaseConnection, event_queue: Queue):
        self.db_connection: DatabaseConnection = db_connection
        self.event_queue: Queue = event_queue
        self.running: bool = False
        self.poll_interval: int = 60 # Seconds
        self.named_queries: NamedQeries = NamedQeries()

    def start(self):
        logger.info("Starting event producer")
        self.running = True

        while self.running:
            try:
                events: List[DbEvent] = self._fetch_unprocessed_events()

                for event in events:
                    self.event_queue.put(event)
                    logger.info(f"Produced event: ID={event.id}, Type={event.event_type}")
                if events:
                    self._mark_events_as_processed([event.id for event in events])
                time.sleep(self.poll_interval)

            except Exception as e:
                logger.error(f"Error in event producer: {e}")
                time.sleep(self.poll_interval)
    
    def stop(self):
        logger.info("Stopping event producer")
        self.running = False
        
    def _fetch_unprocessed_events(self) -> List[DbEvent]:
        query: str = self.named_queries.QUERIES['SELECT_UNPROCESSED_DB_EVENTS']

        try:
            result = self.db_connection.execute_query(query)
            events: List[DbEvent] = [DbEvent.from_db_record(record) for record in result]
            logger.info(f"Fetched {len(events)} unprocessed events")
            return events
        except Exception as e:
            logger.error(f"Failed to fetch unprocessed events: {e}")
            return []
    
    def _mark_events_as_processed(self, event_ids: List[int]):
        if not event_ids:
            return
        
        placeholders = ','.join(['%s']*len(event_ids))
        query = self.named_queries.QUERIES['SELECT_DB_EVENT_BY_IDS'] + f"({placeholders})"        

        try:
            affected_rows = self.db_connection.execute_update(query, tuple(event_ids))
            logger.info(f"Marked {affected_rows} events as processed")
        except Exception as e:
            logger.error(f"Failed to mark events as processed: {e}")