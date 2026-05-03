"""APTSimulator — top-level facade."""
from __future__ import annotations
from typing import List, Set
from .phases import TTP, Phase
from .techniques import TECHNIQUES, TECHNIQUE_MAP
from .campaign import APTCampaign, CampaignEvent


class APTSimulator:
    def __init__(self) -> None:
        self._campaigns: List[APTCampaign] = []

    def create_campaign(self, name: str, ttp_ids: List[str]) -> APTCampaign:
        """Build a campaign from a list of TTP IDs."""
        campaign = APTCampaign(name=name)
        for tid in ttp_ids:
            if tid in TECHNIQUE_MAP:
                campaign.add_ttp(TECHNIQUE_MAP[tid])
        self._campaigns.append(campaign)
        return campaign

    def run_campaign(self, campaign: APTCampaign) -> List[CampaignEvent]:
        return campaign.execute()

    def available_techniques(self, phase: Phase = None) -> List[TTP]:
        if phase:
            return [t for t in TECHNIQUES if t.phase == phase]
        return list(TECHNIQUES)

    def full_kill_chain(self) -> APTCampaign:
        """Return a campaign covering all phases."""
        ids = ["T1046", "T1566", "T1053", "T1021", "T1041"]
        return self.create_campaign("Full Kill Chain", ids)
