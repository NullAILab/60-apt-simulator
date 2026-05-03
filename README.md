# APT Simulator

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![Tests](https://img.shields.io/badge/tests-16%20passed-brightgreen)
![License](https://img.shields.io/badge/license-MIT-green)

A MITRE ATT&CK-based Advanced Persistent Threat simulation framework for red team exercises and detection engineering. Models multi-phase attack campaigns — reconnaissance, initial access, persistence, lateral movement, and exfiltration — with IOC generation and detection rule matching.

---

## Features

- **MITRE ATT&CK TTPs** — 15 pre-built techniques across all kill-chain phases
- **Campaign execution** — sequence TTPs with simulated timestamps and event logs
- **IOC generation** — each TTP produces realistic indicators of compromise
- **Detection matching** — evaluate campaigns against a set of detection rule keywords
- **Full kill chain** — one-call method covering all phases end-to-end

---

## Project Structure

```
60-apt-simulator/
├── src/
│   ├── phases.py        # Phase enum and TTP dataclass
│   ├── techniques.py    # 15 MITRE ATT&CK techniques
│   ├── campaign.py      # APTCampaign — execute, detect, IOCs
│   └── simulator.py     # APTSimulator facade
└── tests/
    └── test_apt_simulator.py
```

---

## Quick Start

```python
from src.simulator import APTSimulator
from src.phases import Phase

sim = APTSimulator()

# Build a targeted campaign
campaign = sim.create_campaign("Operation Shadow", ["T1566", "T1053", "T1041"])
events = sim.run_campaign(campaign)

for event in events:
    print(f"[{event.ttp.phase.name}] {event.ttp.id} — {event.ttp.name}")
    print(f"  IOCs: {event.iocs}")

# Check detection coverage
detected = campaign.detect({"nmap", "cron", "powershell"})
print(f"Detected {len(detected)} of {len(events)} techniques")

# Run a full kill chain
full = sim.full_kill_chain()
full.execute()
```

---

## MITRE ATT&CK Coverage

| Phase | Technique ID | Name |
|-------|-------------|------|
| Recon | T1046 | Network Service Scanning |
| Recon | T1595 | Active Scanning |
| Initial Access | T1566 | Phishing |
| Initial Access | T1190 | Exploit Public-Facing App |
| Persistence | T1053 | Scheduled Task/Job |
| Persistence | T1547 | Boot/Logon Autostart |
| Lateral Movement | T1021 | Remote Services |
| Lateral Movement | T1550 | Use Alternate Auth Material |
| Exfiltration | T1041 | Exfil Over C2 Channel |
| Exfiltration | T1048 | Exfil Over Alt Protocol |

---

## Running Tests

```bash
python -m pytest tests/ -v
```

---

## References

- [MITRE ATT&CK Framework](https://attack.mitre.org/)
- [Atomic Red Team](https://github.com/redcanaryco/atomic-red-team)
- [MITRE Caldera](https://github.com/mitre/caldera)
