# Findings Explained


## SUID Binaries

SUID allows a program to execute with the permission level of the file owner.

Misconfigured SUID binaries may allow privilege escalation if abused.


---

## Writable Directories

World-writable locations can create security risks if sensitive files or scripts can be modified.


---

## Cron Jobs

Scheduled tasks running with elevated permissions may become escalation paths when incorrectly configured.


---

## Linux Capabilities

Capabilities provide specific privileged operations without full root access.

Incorrect capabilities may increase system risk.
