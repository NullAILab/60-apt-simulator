"""APT campaign phases and TTP definitions."""
from __future__ import annotations
from dataclasses import dataclass, field
from enum import Enum
from typing import List


class Phase(Enum):
    RECON            = "Reconnaissance"
    INITIAL_ACCESS   = "Initial Access"
    PERSISTENCE      = "Persistence"
    LATERAL_MOVEMENT = "Lateral Movement"
    EXFILTRATION     = "Exfiltration"


@dataclass
class TTP:
    id:          str
    name:        str
    phase:       Phase
    description: str
    iocs:        List[str] = field(default_factory=list)  # indicators of compromise

    def __str__(self) -> str:
        return f"[{self.phase.value}] {self.id}: {self.name}"
