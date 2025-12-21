from typing import Dict

class NamedQeries:
    QUERIES: Dict[str, str] = {
            "SELECT_UNPROCESSED_DB_EVENTS": """
                SELECT id, csv_data_id, event_type, data, produced, created_at
                FROM csv_events 
                WHERE produced = 0 
                ORDER BY created_at ASC
                """,
            "SELECT_DB_EVENT_BY_IDS": """
                UPDATE csv_events SET produced = 1
                WHERE id IN
                """
        }
        

