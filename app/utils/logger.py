from datetime import datetime
import csv
import os
from typing import List, Dict, Any

class AuditLogger:
    def __init__(self, log_file="audit_logs.csv"):
        self.logs: List[Dict[str, Any]] = []
        self.log_file = log_file
        self._load_logs()

    def _load_logs(self):
        """Load existing logs from CSV file."""
        if not os.path.exists(self.log_file):
            return
            
        try:
            with open(self.log_file, 'r', newline='', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    # Convert types back
                    row['allowed'] = row['allowed'] == 'True'
                    row['risk_score'] = float(row['risk_score'])
                    self.logs.append(row)
        except Exception as e:
            print(f"Error loading logs: {e}")

    def log_query(self, query: str, result: Dict[str, Any]):
        """
        Logs a query and its result.
        """
        entry = {
            "timestamp": datetime.now().isoformat(),
            "query": query,
            "allowed": result["allowed"],
            "block_reason": result.get("block_reason") or "",
            "block_type": result.get("block_type") or "",
            "risk_score": result.get("risk_score", 0.0),
            "pii_warning": result.get("pii_warning") or ""
        }
        self.logs.append(entry)
        self._save_log(entry)

    def _save_log(self, entry: Dict[str, Any]):
        """Append a single log entry to CSV."""
        file_exists = os.path.exists(self.log_file)
        
        try:
            with open(self.log_file, 'a', newline='', encoding='utf-8') as f:
                fieldnames = ["timestamp", "query", "allowed", "block_reason", "block_type", "risk_score", "pii_warning"]
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                
                if not file_exists:
                    writer.writeheader()
                
                writer.writerow(entry)
        except Exception as e:
            print(f"Error saving log: {e}")

    def get_logs(self) -> List[Dict[str, Any]]:
        """
        Returns all logs.
        """
        return self.logs
