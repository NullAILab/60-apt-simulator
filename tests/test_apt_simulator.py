"""Tests for APT simulator."""
from __future__ import annotations
import unittest
from src.phases import Phase, TTP
from src.techniques import TECHNIQUES, TECHNIQUE_MAP
from src.campaign import APTCampaign
from src.simulator import APTSimulator


class TestTechniques(unittest.TestCase):
    def test_techniques_nonempty(self):
        self.assertGreater(len(TECHNIQUES), 10)

    def test_technique_map_keys(self):
        for ttp in TECHNIQUES:
            self.assertIn(ttp.id, TECHNIQUE_MAP)

    def test_all_phases_covered(self):
        phases = {t.phase for t in TECHNIQUES}
        for p in Phase:
            self.assertIn(p, phases)

    def test_ttp_str(self):
        ttp = TECHNIQUES[0]
        s = str(ttp)
        self.assertIn(ttp.id, s)


class TestCampaign(unittest.TestCase):
    def setUp(self):
        self.ttp1 = TECHNIQUE_MAP["T1046"]
        self.ttp2 = TECHNIQUE_MAP["T1566"]
        self.campaign = APTCampaign(name="Test")
        self.campaign.add_ttp(self.ttp1)
        self.campaign.add_ttp(self.ttp2)

    def test_add_ttp(self):
        self.assertEqual(len(self.campaign.ttps), 2)

    def test_execute_returns_events(self):
        events = self.campaign.execute()
        self.assertEqual(len(events), 2)

    def test_events_ordered(self):
        events = self.campaign.execute()
        times = [e.simulated_time for e in events]
        self.assertEqual(times, sorted(times))

    def test_phases_used(self):
        phases = self.campaign.phases_used()
        self.assertIn(Phase.RECON, phases)
        self.assertIn(Phase.INITIAL_ACCESS, phases)

    def test_generate_iocs(self):
        iocs = self.campaign.generate_iocs()
        self.assertGreater(len(iocs), 0)
        self.assertTrue(all(isinstance(ioc, str) for ioc in iocs))

    def test_detect_with_matching_rule(self):
        self.campaign.execute()
        detected = self.campaign.detect({"nmap"})
        self.assertGreater(len(detected), 0)
        self.assertTrue(detected[0].detected)

    def test_detect_no_match(self):
        self.campaign.execute()
        detected = self.campaign.detect({"ZZZNOMATCH"})
        self.assertEqual(len(detected), 0)


class TestAPTSimulator(unittest.TestCase):
    def setUp(self):
        self.sim = APTSimulator()

    def test_create_campaign(self):
        c = self.sim.create_campaign("Test", ["T1046", "T1566"])
        self.assertEqual(len(c.ttps), 2)

    def test_run_campaign(self):
        c = self.sim.create_campaign("Run", ["T1046"])
        events = self.sim.run_campaign(c)
        self.assertEqual(len(events), 1)

    def test_available_techniques_filter(self):
        recon = self.sim.available_techniques(Phase.RECON)
        self.assertGreater(len(recon), 0)
        for t in recon:
            self.assertEqual(t.phase, Phase.RECON)

    def test_full_kill_chain(self):
        c = self.sim.full_kill_chain()
        phases = {e.ttp.phase for e in c.execute()}
        self.assertGreater(len(phases), 1)

    def test_unknown_ttp_id_skipped(self):
        c = self.sim.create_campaign("Test", ["T9999", "T1046"])
        self.assertEqual(len(c.ttps), 1)


if __name__ == "__main__":
    unittest.main()
