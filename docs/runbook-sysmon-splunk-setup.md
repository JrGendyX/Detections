# Runbook: Collect Sysmon, PowerShell and Security logs into Splunk

**Purpose:** central collection of endpoint logs from a Windows 11 host into Splunk for detection testing.
**Audience:** a person with administrator access and no prior context.
**Last tested:** 2026-12-06
**Tested on:** Windows 11 host, Sysmon [15.22], Splunk Universal Forwarder [10.6.0.5], Splunk Enterprise on a Debian VM

## Prerequisites
- Splunk Enterprise is running and receiving on port 9997.
- Splunk Universal Forwarder is installed on the host and connected to the Splunk server.
- Splunk Add-on for Sysmon is installed on the Splunk server.
- An administrator PowerShell window.

## Steps
1. **Create a restore point.** Start menu > "Create a restore point" > Create. Name it before-sysmon.
2. **Install Sysmon with the SwiftOnSecurity config.** Extract both to C:\Tools\Sysmon, then:
   `.\Sysmon64.exe -accepteula -i sysmonconfig-export.xml`
   Check: `Get-Service Sysmon64` shows Running.
3. **Turn on PowerShell script block logging.**
   `$p = "HKLM:\SOFTWARE\Policies\Microsoft\Windows\PowerShell\ScriptBlockLogging"`
   `New-Item -Path $p -Force`
   `Set-ItemProperty -Path $p -Name EnableScriptBlockLogging -Value 1`
4. **Turn on command-line process auditing.**
   `auditpol /set /subcategory:"Process Creation" /success:enable`
   `reg add "HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System\Audit" /v ProcessCreationIncludeCmdLine_Enabled /t REG_DWORD /d 1 /f`
5. **Turn on scheduled-task auditing.**
   `auditpol /set /subcategory:"Other Object Access Events" /success:enable`
6. **Tell the forwarder what to collect.** Back up first:
   `Copy-Item "C:\Program Files\SplunkUniversalForwarder\etc\system\local\inputs.conf" "C:\Program Files\SplunkUniversalForwarder\etc\system\local\inputs.conf.bak"`
   Then add stanzas for Security (with a whitelist of event IDs 4624, 4625, 4688, 4720, 4698, 1102), System, Application, Microsoft-Windows-Sysmon/Operational (renderXml = true) and Microsoft-Windows-PowerShell/Operational. All use index = main.
7. **Restart the forwarder.** `Restart-Service SplunkForwarder`

## Verify
Wait two minutes, then run in Splunk (time range: last 15 minutes):
`index=main | stats count by sourcetype`
Expected: Sysmon, PowerShell, Security, System and Application.
Run `whoami` on the host, then search `index=main EventCode=1 Image="*\\whoami.exe"` to see your own command.

## Common failures
| Symptom | Cause | Fix |
|---|---|---|
| Only Application, System and Security arrive | inputs.conf missing the Sysmon and PowerShell stanzas, or saved as inputs.conf.txt | Check the file name and contents, restart the forwarder |
| Nothing arrives | Wrong index name, or the index does not exist | Check index names in Splunk, Settings > Indexes |
| Security log empty | Forwarder not running as Local System | Check the service account |
| Fields missing on Sysmon events | Add-on for Sysmon not installed on the server | Install it and restart Splunk |
| Events arrive but EventCode and Image fields are missing | Splunk Add-on for Sysmon or for Microsoft Windows not installed, or a custom sourcetype was set | Install both add-ons from Splunkbase (file install if the in-app install fails); do not set a custom sourcetype on the Sysmon input |

## Rollback
- Uninstall Sysmon: `.\Sysmon64.exe -u`
- Restore the saved inputs.conf.bak and restart the forwarder.
- Remove script block logging: `Remove-ItemProperty -Path "HKLM:\SOFTWARE\Policies\Microsoft\Windows\PowerShell\ScriptBlockLogging" -Name EnableScriptBlockLogging`
