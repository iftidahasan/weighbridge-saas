"""Offline-first sync service: queue weighings locally, sync when online."""

from typing import List, Dict, Any
from datetime import datetime, timezone


class SyncService:
    def __init__(self, interval_seconds: int = 30):
        self.interval_seconds = interval_seconds
        self.pending: List[Dict[str, Any]] = []

    def enqueue(self, record: Dict[str, Any]) -> None:
        """Add a record to the offline sync queue."""
        record["queued_at"] = datetime.now(timezone.utc).isoformat()
        self.pending.append(record)

    def drain(self) -> List[Dict[str, Any]]:
        """Return and clear all pending records for sync to server."""
        batch = list(self.pending)
        self.pending.clear()
        return batch

    def is_online(self) -> bool:
        """Placeholder: override with real connectivity check."""
        return True