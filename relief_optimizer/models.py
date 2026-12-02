from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class ReliefItem:
    item_id: str
    name: str
    destination: str
    weight: int
    value: int
    urgency: int
    deadline: int

    def priority_key(self):
        # Smaller deadline = sooner need; larger urgency/value = higher priority.
        return (self.deadline, -self.urgency, -self.value)


@dataclass(frozen=True)
class PathResult:
    distance: float
    path: List[str]
