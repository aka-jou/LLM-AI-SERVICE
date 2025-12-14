from sqlalchemy.orm import Session
from sqlalchemy import and_, text
from typing import List, Dict
from ..models import EventModel


class EventRepository:
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_estrus_intervals(self, cattle_id: str) -> List[Dict]:
        
        query = text("""
            SELECT 
                e.event_date,
                DATEDIFF(e.event_date, 
                    LAG(e.event_date) OVER (PARTITION BY e.cattle_id ORDER BY e.event_date)
                ) as days_since_last_estrus
            FROM events e
            JOIN event_details_estrus eds ON e.id = eds.event_id
            WHERE e.cattle_id = :cattle_id 
                AND e.event_type = 'estrus_check'
                AND e.is_deleted = FALSE
            ORDER BY e.event_date
        """)
        
        results = self.db.execute(query, {"cattle_id": cattle_id}).fetchall()
        
        estrus_events = []
        for row in results:
            if row[1] is not None:
                estrus_events.append({
                    'event_date': row[0],
                    'days_since_last_estrus': float(row[1])
                })
        
        return estrus_events
    
    def get_weight_events(self, cattle_id: str) -> List[Dict]:
        
        query = text("""
            SELECT 
                e.event_date,
                edw.weight_kg,
                edw.body_condition
            FROM events e
            JOIN event_details_weight edw ON e.id = edw.event_id
            WHERE e.cattle_id = :cattle_id 
                AND e.event_type = 'weight'
                AND e.is_deleted = FALSE
            ORDER BY e.event_date
        """)
        
        results = self.db.execute(query, {"cattle_id": cattle_id}).fetchall()
        
        weight_events = []
        for row in results:
            weight_events.append({
                'event_date': row[0],
                'weight_kg': float(row[1]),
                'body_condition': float(row[2]) if row[2] else None
            })
        
        return weight_events