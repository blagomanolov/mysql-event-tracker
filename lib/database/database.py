import logging
import mysql.connector
from typing import Optional, List, Tuple
from mysql.connector import pooling
from configs.env_config import EnvConfigs

logger: logging.Logger = logging.getLogger(__name__)

class DatabaseConnection:
    def __init__(self, config: EnvConfigs):
        self.config = config.configs
        self.pool: Optional[pooling.MySQLConnectionPool] = None
        self._create_pool()
    
    def _create_pool(self):
        try:
            self.pool: pooling.MySQLConnectionPool = pooling.MySQLConnectionPool(
                pool_name='db_event_pool',
                pool_size=5,
                pool_reset_session=True,
                host=self.config.host,
                port=self.config.port,
                database=self.config.database,
                user=self.config.username,
                password=self.config.password
            )
            logger.info("Database connection pool created successfully")
        except Exception as e:
            logger.error(f"Failed to create database connection pool: {e}")
            raise
    
    def get_connection(self):
        if not self.pool:
            raise RuntimeError("Database connection pool not initialized.")
        try:
            connection = self.pool.get_connection()
            logger.info("Database connection acquired from pool")
            return connection
        except Exception as e:
            logger.error(f"Failed to get database connection: {e}")
            raise
    
    def execute_query(self, query: str, params: Optional[Tuple] = None) -> List[Tuple]:
        connection = None
        cursor = None
        try:
            connection = self.get_connection()
            cursor = connection.cursor()
            cursor.execute(query, params or ())
            result = cursor.fetchall()
            logger.info(f"Query executed successfully: {query}")
            return result
        except Exception as e:
            logger.error(f"Failed to execute query: {e}")
            raise
        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()

    def execute_update(self, query: str, params: Optional[Tuple] = None) -> int:
        connection = None
        cursor = None
        try:
            connection = self.get_connection()
            cursor = connection.cursor()
            cursor.execute(query, params or ())
            connection.commit()
            affected_rows = cursor.rowcount
            logger.info(f"Update query executed successfully: {query}, affected rows: {affected_rows}")
            return affected_rows
        except Exception as e:
            if connection:
                connection.rollback()
            logger.error(f"Failed to execute update query: {e}")
            raise
        finally:
            if cursor: 
                cursor.close()
            if connection:
                connection.close()