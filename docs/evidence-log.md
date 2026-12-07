\# Evidence log (lab example, not an audit)



Purpose: shows how I record evidence so it still makes sense in six months: date, source, environment, period and result.

Collected by: Ali El Gendy. Collected on: 2026-12-06.



| Date | Objective | Evidence | Source | Environment | Period | Result | Notes |

|------|-----------|----------|--------|-------------|--------|--------|-------|

| 2026-12-06 | Endpoint logs are collected centrally | Event counts by source type (Application, PowerShell, Security, System, Sysmon) | Splunk search 1 | Windows 11 lab host | last 15 min | Pass | screenshots/evidence-01-sourcetypes.png |

| 2026-12-06 | Sysmon events are collected and parsed | Event counts by Sysmon event code: 1, 11, 22 | Splunk search 2 | Windows 11 lab host | last 24 hours | Pass | screenshots/evidence-02-sysmon-eventcodes.png |

| 2026-12-06 | PowerShell script block logging is enabled | Event 4104 containing a test string | Splunk search 3 | Windows 11 lab host | last 15 min | Pass | 2 events; screenshots/evidence-03-powershell-4104.png |

| 2026-12-06 | Process creation records the command line | Sysmon event 1, CommandLine field shows the executed command | Splunk search 4 | Windows 11 lab host | last 15 min | Pass | screenshots/evidence-04-process-cmdline.png |

| 2026-12-06 | Log retention is configured | Index main: 188697600 seconds (2184 days) | Splunk REST search 5 | Splunk on Debian VM | n/a | Partial | Splunk default; size cap 500000 MB; screenshots/evidence-05-retention.png |



\## Gaps

\- Only one host is collected, so this is not representative of a production environment.

\- Windows Security event 4688 was not collected during testing; the cause is not yet identified. Sysmon event 1 is used as evidence of process command lines instead.

\- The Security log uses a whitelist of event IDs; share-access events (5140) are not collected.

\- Retention is set to the Splunk default (2184 days). Effective retention also depends on the disk size of the VM, which has not been verified.

\- No alerting is configured yet; this log covers collection only.



\## Searches used

&#x20;   1. index=main | stats count by sourcetype

&#x20;   2. index=main source="XmlWinEventLog:Microsoft-Windows-Sysmon/Operational" | stats count by EventCode

&#x20;   3. index=main EventCode=4104 "evidence-dec5"

&#x20;   4. index=main source="XmlWinEventLog:Microsoft-Windows-Sysmon/Operational" EventCode=1 "cmdline-test"

&#x20;   5. | rest /services/data/indexes/main | table title frozenTimePeriodInSecs maxTotalDataSizeMB

