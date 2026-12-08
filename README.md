# Detections

Sigma detection rules mapped to MITRE ATT&CK, tested in a home lab
and converted to Splunk SPL.

## Lab setup
- SIEM: Splunk Enterprise on a Debian VM
- Endpoint: Windows 11 host with Sysmon (SwiftOnSecurity config)
  and Splunk Universal Forwarder
- Logs collected: Sysmon, Windows Security, PowerShell

## Testing policy
- Harmless techniques are tested on the host, with cleanup.
- Dangerous techniques (credential dumping, log clearing, disabling
  Defender, shadow-copy deletion) are tested by replaying sample data.

## Rules
| # | Technique | Tactic | Main log source | Test method |
|---|-----------|--------|-----------------|-------------|
| 1 | T1059.001 PowerShell | Execution | PowerShell 4104, Sysmon 1 | Host (harmless) |
| 2 | T1547.001 Run keys | Persistence | Sysmon 13 | Host (harmless) |
| 3 | T1053.005 Scheduled task | Persistence | Security 4698, Sysmon 1 | Host (harmless) |
| 4 | T1136.001 Local account | Persistence | Security 4720, Sysmon 1 | Host (harmless) |
| 5 | T1070.001 Clear event logs | Defense Evasion | Security 1102, Sysmon 1 | Replay |
| 6 | T1218.011 Rundll32 | Defense Evasion | Sysmon 1, 7 | Host (harmless) |
| 7 | T1543.003 Windows service | Persistence | System 7045, Sysmon 1, 13 | Host (harmless) |
| 8 | T1003.001 LSASS memory | Credential Access | Sysmon 10 | Replay |
| 9 | T1562.001 Disable security tools | Defense Evasion | Sysmon 1, 13 | Replay |
| 10 | T1105 Ingress tool transfer | Command and Control | Sysmon 1, 3, 22 | Host (harmless) |
| 11 | T1021.002 SMB admin shares | Lateral Movement | Security 5140, 4624 | Replay |
| 12 | T1218.005 Mshta | Defense Evasion | Sysmon 1 | Host (harmless) |
| 13 | T1490 Inhibit system recovery | Impact | Sysmon 1 | Replay |
| 14 | T1197 BITS jobs | Defense Evasion | Sysmon 1 | Host (harmless) |
| 15 | T1087 Account discovery | Discovery | Sysmon 1, Security 4688 | Host (harmless) |

## Setup log
- 2026-12-01: Sysmon <version> installed with SwiftOnSecurity config.
  Evidence: screenshots/sysmon-running.png

## Results summary
- Rules written and validated with sigma check: 15 of 15 planned 
- Tested live on the lab host with harmless commands: [15]
- Tested on replay data (Splunk attack_data): [1]
- Written but not tested: [1]

## Notes on the approach
- Sigma rules are converted to Splunk SPL with sigma-cli (Splunk and Sysmon pipelines).
- The converted queries needed two edits for this lab: `index=main` added, and the Sysmon source changed to `XmlWinEventLog:Microsoft-Windows-Sysmon/Operational` to match the forwarder.
- Dangerous techniques (credential dumping, log clearing, shadow copy deletion) were not run on the host: replay data or non-destructive commands only.
- Several tests prove that a command pattern is detected, not that a real attack would be caught. Where a test was a no-op or failed command, the table says so.

## Known limitations
- Single host, no production-like noise, so false-positive rates are not measured.
- Some rules (for example LSASS access) would need allowlists in a real environment.
![ATT&CK coverage](screenshots/attack-coverage.png)