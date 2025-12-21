import logging
import time
from typing import Callable
from queue import Queue, Empty

from lib.event import DbEvent

logger: logging.Logger = logging.getLogger(__name__)

class EventConsumer:
    def __init__(self, event_queue: Queue, processor_func: Callable[[DbEvent], None]):
        self.event_queue: Queue = event_queue
        self.processor_func = processor_func
        self.running = False

    def start(self):
        logger.info("Starting event consumer")
        self.running = True

        while self.running:
            try:
                event = self.event_queue.get(timeout=1)
                self._process_event(event)
                self.event_queue.task_done()
            except Empty:
                continue
            except Exception as e:
                logger.error(f"Error in event consumer: {e}")
                time.sleep(1)
    
    def stop(self):
        logger.info("Stopping event consumer")
        self.running = False
    
    def _process_event(self, event: DbEvent):
        try:
            logger.info(f"Processing event: ID={event.id}, Type={event.event_type}")
            logger.info(event)
            self.processor_func(event)
        except Exception as e:
            logger.error(f"Failed to process event {event.id}: {e}")
    

