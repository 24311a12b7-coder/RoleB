from abc import ABC, abstractmethod
from typing import Any

class CachePolicy(ABC):
    def __init__(self, capacity: int):
        self.capacity = capacity

    @abstractmethod
    def get(self, key: str) -> tuple[bool, Any]:
        """Return (hit, value) and update policy metadata on a hit."""

    @abstractmethod
    def put(self, key: str, value: Any) -> str | None:
        """Insert after a miss. Return the evicted key, if any."""

    @abstractmethod
    def keys(self) -> list[str]:
        """Current keys, for display."""