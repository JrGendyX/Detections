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
| # | Technique | Rule file | Tested how | Result | False positives |
|---|-----------|-----------|------------|--------|-----------------|
| 1 | T1059.001 Encoded PowerShell | rules/... | Harmless encoded command | Fires | (notes) |

## Setup log
- 2026-12-01: Sysmon <version> installed with SwiftOnSecurity config.
  Evidence: screenshots/sysmon-running.png