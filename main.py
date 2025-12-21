import os
import logging
from pathlib import Path
from dotenv import load_dotenv
import sys
from filelock import FileLock
from queue import Queue
import signal
import threading
import time

from configs.env_config import EnvConfigs
from configs.logging_config import LoggingConfig
from lib.database.database import DatabaseConnection
from lib.event_producer import EventProducer
from lib.event_consumer import EventConsumer
from lib.event import DbEvent

def load_env_file():
    env_path: Path = Path(__file__).parent / '.env'
    if env_path.exists():
        load_dotenv(env_path)


def event_processor(event: DbEvent):
    logger.info(f"Event received: ID={event.id}, Type={event.event_type}")
    sys.stdout.flush()

def signal_handler(signum, frame, logger, producer, consumer):
    logger.info(f"Received shutdown signal: {signum}")
    if producer:
        producer.stop()
    if consumer:
        consumer.stop()
    sys.exit(0)

load_env_file()
LoggingConfig()
logger: logging.Logger = logging.getLogger(__name__)

def main():
    logger.info("-"*30)
    logger.info('DATABASE EVENT MONITOR APPLICATION STARTING')
    logger.info("-"*30)
    sys.stdout.flush()

    producer, consumer = (None, None)

    lock: FileLock = FileLock('main.py.lock')

    with lock:
        try:
            logger.info("Create database configuration ...")
            db_config: EnvConfigs = EnvConfigs()
            logger.info("Creating database connection ...")
            db_connection: DatabaseConnection = DatabaseConnection(db_config)
            sys.stdout.flush()

            logger.info("Creating event queue ...")
            event_queue: Queue = Queue()
            sys.stdout.flush()

            logger.info("Creating producer and consumer ...")
            producer: EventProducer = EventProducer(db_connection, event_queue)
            consumer: EventConsumer = EventConsumer(event_queue, event_processor)
            sys.stdout.flush()

            def sigint_handler(sig, frame):
                signal_handler(sig, frame, logger, producer, consumer)
            
            signal.signal(signal.SIGINT, sigint_handler)
            signal.signal(signal.SIGTERM, sigint_handler)

            logger.info("Starting producer and consumer threads ...")
            
            producer_thread: threading.Thread = threading.Thread(target=producer.start, name='EventProducer')
            consumer_thread: threading.Thread = threading.Thread(target=consumer.start, name='EventConsumer')

            producer_thread.start()
            consumer_thread.start()
            sys.stdout.flush()

            logger.info("Application started successfully!")
            logger.info("Monitoring for database events. Press Ctr+C to stop.")
            logger.info("="*30)
            sys.stdout.flush()

            try:
                while True:
                    time.sleep(1)
            except KeyboardInterrupt:
                logger.info("Keyboard interrupt received")
                signal_handler(signal.SIGINT, None, logger, producer, consumer)
                
        except Exception as e:
            logger.error(f"Application error: {e}")
            sys.stdout.flush()
            return 1
        finally:
            logger.info("Application shutdown complete")
            sys.stdout.flush()


if __name__ == "__main__":
    sys.exit(main())