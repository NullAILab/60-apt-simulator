"""APT campaign — chains TTPs and simulates execution timeline."""
from __future__ import annotations
import time
from dataclasses import dataclass, field
from typing import List, Set

from .phases import TTP, Phase


@dataclass
class CampaignEvent:
    ttp:       TTP
    simulated_time: float  # relative seconds from campaign start
    detected:  bool = False
    detail:    str  = ""


@dataclass
class APTCampaign:
    name:      str
    ttps:      List[TTP] = field(default_factory=list)
    events:    List[CampaignEvent] = field(default_factory=list)

    def add_ttp(self, ttp: TTP) -> None:
        self.ttps.append(ttp)

    def execute(self) -> List[CampaignEvent]:
        """Simulate executing the campaign, returning a timeline of events."""
        self.events = []
        t = 0.0
        for ttp in self.ttps:
            event = CampaignEvent(ttp=ttp, simulated_time=t, detail=f"Executed: {ttp.name}")
            self.events.append(event)
            t += 60.0 + len(ttp.description)  # simulated time gap
        return self.events

    def detect(self, detection_rules: Set[str]) -> List[CampaignEvent]:
        """
        Mark events as detected if any of their IOCs match detection_rules.
        Returns list of detected events.
        """
        detected = []
        for event in self.events:
            for ioc in event.ttp.iocs:
                if any(rule.lower() in ioc.lower() for rule in detection_rules):
                    event.detected = True
                    detected.append(event)
                    break
        return detected

    def phases_used(self) -> List[Phase]:
        seen, phases = set(), []
        for ttp in self.ttps:
            if ttp.phase not in seen:
                phases.append(ttp.phase)
                seen.add(ttp.phase)
        return phases

    def generate_iocs(self) -> List[str]:
        iocs = []
        for ttp in self.ttps:
            iocs.extend(ttp.iocs)
        return list(dict.fromkeys(iocs))  # deduplicated, order preserved
