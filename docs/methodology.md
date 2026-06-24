# RootScope Methodology


## Overview

RootScope follows a structured post-exploitation enumeration methodology used during Linux security assessments.

After initial access is obtained during an authorized penetration test, the next objective is understanding the system environment and identifying possible privilege escalation paths.


---

# Phase 1: System Enumeration

The first stage collects information about the target system.

Collected information includes:

- Hostname
- Operating system
- Kernel version
- Current user context


Understanding system details helps identify outdated software, weak configurations, and possible escalation opportunities.


---

# Phase 2: User Analysis

User permissions are reviewed to understand access levels.

RootScope analyzes:

- Current privileges
- User groups
- Available system accounts


Weak user permissions are a common cause of privilege escalation vulnerabilities.


---

# Phase 3: Privilege Discovery

The tool searches for common Linux privilege escalation indicators.

Checks include:

- SUID files
- Writable directories
- Cron configurations
- Linux capabilities


These areas are commonly reviewed during manual penetration testing.


---

# Phase 4: Reporting

Collected information is converted into a structured Markdown report.

Clear reporting allows security teams to understand findings and apply proper remediation.
