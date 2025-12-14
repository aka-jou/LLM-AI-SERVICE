from sqlalchemy.orm import Session
from sqlalchemy import func, and_, text
from typing import List, Dict, Optional
from datetime import datetime
from ..models import CattleModel, EventModel


class CattleRepository:
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_cattle_by_id(self, cattle_id: str) -> Optional[CattleModel]:
        return self.db.query(CattleModel).filter(
            and_(
                CattleModel.id == cattle_id,
                CattleModel.is_deleted == False
            )
        ).first()
    
    def get_cattle_with_stats(self, cattle_id: str) -> Optional[Dict]:
        
        query = text("""
            SELECT 
                c.id as cattle_id,
                c.health_score,
                
                (SELECT weight_kg FROM event_details_weight edw
                 JOIN events e ON e.id = edw.event_id
                 WHERE e.cattle_id = c.id AND e.is_deleted = FALSE
                 ORDER BY e.event_date DESC LIMIT 1) as current_weight_kg,
                
                (SELECT AVG(body_condition) FROM event_details_weight edw
                 JOIN events e ON e.id = edw.event_id
                 WHERE e.cattle_id = c.id AND e.is_deleted = FALSE) as body_condition_avg,
                
                (SELECT COUNT(*) FROM events e
                 JOIN event_details_weight edw ON e.id = edw.event_id
                 WHERE e.cattle_id = c.id AND e.is_deleted = FALSE) as total_weight_records
                
            FROM cattle c
            WHERE c.id = :cattle_id AND c.is_deleted = FALSE
        """)
        
        result = self.db.execute(query, {"cattle_id": cattle_id}).fetchone()
        
        if not result:
            return None
        
        data = {
            'cattle_id': result[0],
            'health_score': result[1] or 100,
            'current_weight_kg': float(result[2]) if result[2] else 0.0,
            'body_condition_avg': float(result[3]) if result[3] else 3.0,
            'total_weight_records': result[4] or 0
        }
        
        # ✅ CORREGIDO PARA POSTGRESQL
        intervals_query = text("""
            SELECT 
                EXTRACT(DAY FROM (e.event_date - 
                    LAG(e.event_date) OVER (PARTITION BY e.cattle_id ORDER BY e.event_date)
                )) as days_diff
            FROM events e
            JOIN event_details_weight edw ON e.id = edw.event_id
            WHERE e.cattle_id = :cattle_id 
                AND e.event_type = 'weight'
                AND e.is_deleted = FALSE
            ORDER BY e.event_date
        """)
        
        intervals = self.db.execute(intervals_query, {"cattle_id": cattle_id}).fetchall()
        valid_intervals = [i[0] for i in intervals if i[0] is not None and i[0] > 0]
        
        if valid_intervals:
            # ✅ CORREGIDO PARA POSTGRESQL
            age_query = text("""
                SELECT 
                    EXTRACT(YEAR FROM AGE(CURRENT_DATE, c.birth_date)) * 12 + 
                    EXTRACT(MONTH FROM AGE(CURRENT_DATE, c.birth_date)) as age_months
                FROM cattle c
                WHERE c.id = :cattle_id
            """)
            age_result = self.db.execute(age_query, {"cattle_id": cattle_id}).fetchone()
            age_months = age_result[0] if age_result and age_result[0] else 1
            
            avg_gain = sum(valid_intervals) / len(valid_intervals) if valid_intervals else 0
            data['avg_weight_gain_kg_per_month'] = avg_gain
            data['efficiency_score'] = avg_gain / age_months if age_months > 0 else 0
        else:
            data['avg_weight_gain_kg_per_month'] = 0.0
            data['efficiency_score'] = 0.0
        
        return data
    
    def get_ranch_cattle_with_stats(self, ranch_id: str) -> List[Dict]:
        
        cattle_list = self.db.query(CattleModel.id).filter(
            and_(
                CattleModel.ranch_id == ranch_id,
                CattleModel.is_deleted == False
            )
        ).all()
        
        results = []
        for cattle in cattle_list:
            stats = self.get_cattle_with_stats(cattle.id)
            if stats:
                results.append(stats)
        
        return results
    
    def get_ranch_cattle_ids(self, ranch_id: str) -> List[str]:
        
        cattle = self.db.query(CattleModel.id).filter(
            and_(
                CattleModel.ranch_id == ranch_id,
                CattleModel.is_deleted == False
            )
        ).all()
        
        return [c.id for c in cattle]
