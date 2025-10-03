# Database utilities for JSON file operations

import json
import os
from typing import Dict, List, Any, Optional
from datetime import datetime
import uuid

class DatabaseManager:
    """Manages JSON file-based database operations."""
    
    def __init__(self, base_path: str = "database"):
        self.base_path = base_path
    
    def _get_file_path(self, table: str) -> str:
        """Get the full path to a JSON table file."""
        return os.path.join(self.base_path, f"{table}.json")
    
    def read_table(self, table: str) -> List[Dict[str, Any]]:
        """Read all records from a table."""
        file_path = self._get_file_path(table)
        if not os.path.exists(file_path):
            return []
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []
    
    def write_table(self, table: str, data: List[Dict[str, Any]]) -> bool:
        """Write data to a table."""
        file_path = self._get_file_path(table)
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            return True
        except Exception:
            return False
    
    def insert_record(self, table: str, record: Dict[str, Any]) -> str:
        """Insert a new record and return its ID."""
        records = self.read_table(table)
        
        # Generate ID if not provided
        if 'id' not in record:
            record['id'] = str(uuid.uuid4())
        
        # Add timestamp
        record['created_at'] = datetime.now().isoformat()
        record['updated_at'] = datetime.now().isoformat()
        
        records.append(record)
        self.write_table(table, records)
        return record['id']
    
    def update_record(self, table: str, record_id: str, updates: Dict[str, Any]) -> bool:
        """Update a record by ID."""
        records = self.read_table(table)
        
        for i, record in enumerate(records):
            if record.get('id') == record_id:
                records[i].update(updates)
                records[i]['updated_at'] = datetime.now().isoformat()
                self.write_table(table, records)
                return True
        
        return False
    
    def get_record(self, table: str, record_id: str) -> Optional[Dict[str, Any]]:
        """Get a specific record by ID."""
        records = self.read_table(table)
        
        for record in records:
            if record.get('id') == record_id:
                return record
        
        return None
    
    def delete_record(self, table: str, record_id: str) -> bool:
        """Delete a record by ID."""
        records = self.read_table(table)
        
        for i, record in enumerate(records):
            if record.get('id') == record_id:
                del records[i]
                self.write_table(table, records)
                return True
        
        return False
    
    def search_records(self, table: str, filters: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Search records with filters."""
        records = self.read_table(table)
        results = []
        
        for record in records:
            match = True
            for key, value in filters.items():
                if record.get(key) != value:
                    match = False
                    break
            
            if match:
                results.append(record)
        
        return results

# Global database manager instance
db = DatabaseManager()
