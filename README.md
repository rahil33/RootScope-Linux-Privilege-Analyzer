# RootScope Linux Privilege Analyzer 

## Overview

RootScope is a Linux privilege escalation assessment framework designed to automate post-exploitation enumeration and identify potential privilege escalation opportunities in Linux environments.

The project focuses on understanding how attackers analyze compromised systems after gaining initial access and how security teams can identify and fix privilege-related misconfigurations.

RootScope collects system information, user permissions, security configurations, and privilege indicators, then generates structured security reports for analysis.


---

## Why I Built This

During penetration testing, gaining initial access is only one phase of an assessment. After obtaining a limited shell, security professionals perform privilege escalation analysis to understand whether higher-level access is possible.

Instead of only relying on existing enumeration scripts, I created RootScope to understand how privilege escalation discovery works internally.

This project helped me explore:

- Linux security internals
- Post-exploitation enumeration
- Misconfiguration discovery
- Permission analysis
- Automated security reporting


---

## Features

Current capabilities:

✔ System information collection

✔ Kernel and OS identification

✔ Current user analysis

✔ User and group enumeration

✔ Sudo permission checks

✔ SUID binary discovery

✔ Writable directory identification

✔ Cron job analysis

✔ Linux capability enumeration

✔ Automated Markdown reporting


---

## Project Workflow

Linux Target

  ↓

RootScope Engine

  ↓

System Enumeration

  ↓

Privilege Analysis Modules

  ↓

Misconfiguration Discovery

  ↓

Security Report Generation



---

## Project Structure

RootScope-Linux-Privilege-Analyzer/

├── core/
│ └── rootscope.py
│
├── modules/
│ ├── system_enum.py
│ ├── user_analysis.py
│ └── privesc_scanner.py
│
├── reports/
│ └── privilege_report.md
│
├── evidence/
│
├── screenshots/
│
├── docs/
│
├── requirements.txt
└── README.md


---

## Tools & Technologies

Languages:

- Python
- Bash/Linux Commands


Libraries:

- Rich


Environment:

- Kali Linux
- Linux Virtual Machines


Security Concepts:

- Privilege Escalation
- Post Exploitation
- Linux Enumeration
- Misconfiguration Analysis


---

## Installation

Clone repository:

```bash
git clone https://github.com/rahil33/RootScope-Linux-Privilege-Analyzer.git

#Enter directory:

cd RootScope-Linux-Privilege-Analyzer

#Create environment:

python3 -m venv venv

#Activate:

source venv/bin/activate

#Install requirements:

pip install -r requirements.txt

#Usage

#Run:

python core/rootscope.py

#Generated report:

reports/privilege_report.md

---------------------
#Example Findings

RootScope identifies areas such as:

SUID Permissions

Files with elevated execution privileges that may introduce escalation risks.

Cron Jobs

Scheduled tasks that may expose insecure configurations.

Writable Locations

Directories where weak permissions may allow unauthorized modification.

Linux Capabilities

Special permissions assigned to binaries that may increase security risk.

#Screenshots

Execution

Report Generation

#Skills Demonstrated

Linux Privilege Escalation Methodology
Offensive Security Automation
Python Tool Development
Security Documentation
Vulnerability Analysis

#Disclaimer

This project is created strictly for cybersecurity education and authorized security assessments.

Do not run security testing tools against systems without permission.
-----------------------
