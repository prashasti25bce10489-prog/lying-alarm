
import csv
import os
from typing import List, Dict
from config import data,timeformat
from datetime import datetime

FIELDNAMES = ["id", "timestamp", "snooze_count", "note"]

class Storage:
    def __init__(self, path: str = data):
        self.path = path
        if not os.path.exists(self.path):
            with open(self.path, "w", newline='') as f:
                writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
                writer.writeheader()

    def read_all(self) -> List[Dict]:
        rows = []
        if not os.path.exists(self.path):
            return rows
        with open(self.path, newline='') as f:
            reader = csv.DictReader(f)
            for r in reader:
                r["id"] = int(r["id"])
                r["snooze_count"] = int(r["snooze_count"])
                rows.append(r)
        return rows

    def next_id(self) -> int:
        rows = self.read_all()
        if not rows:
            return 1
        return max(r["id"] for r in rows) + 1

    def append_event(self, timestamp: datetime, snooze_count: int, note: str = "") -> Dict:
        nid = self.next_id()
        row = {
            "id": nid,
            "timestamp": timestamp.strftime(timeformat),
            "snooze_count": int(snooze_count),
            "note": note or ""
        }
        with open(self.path, "a", newline='') as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
            writer.writerow(row)
        return row

    def delete(self, id_: int) -> bool:
        rows = self.read_all()
        new = [r for r in rows if r["id"] != id_]
        if len(new) == len(rows):
            return False
        with open(self.path, "w", newline='') as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
            writer.writeheader()
            for r in new:
                writer.writerow({
                    "id": r["id"],
                    "timestamp": r["timestamp"],
                    "snooze_count": r["snooze_count"],
                    "note": r.get("note", "")
                })
        return True

    def clear_all(self):
        """Danger: remove all records (use in tests)."""
        with open(self.path, "w", newline='') as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
            writer.writeheader()