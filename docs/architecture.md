# RootScope Architecture


## Design

User Execution

↓

RootScope Core Engine

↓

Enumeration Modules

↓

Result Parser

↓

Report Generator



---

# Components


## Core Engine

The core engine manages execution flow and coordinates all security checks.


## System Module

Responsible for collecting:

- OS information
- Kernel details
- User context


## User Analysis Module

Responsible for checking:

- User privileges
- Groups
- Accounts


## Privilege Scanner

Identifies potential privilege escalation indicators including:

- SUID
- Cron jobs
- Capabilities


## Reporting System

Generates readable security documentation from collected findings.
