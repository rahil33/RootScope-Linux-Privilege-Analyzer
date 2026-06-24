from rich.console import Console
from datetime import datetime
import sys

sys.path.append(".")


from modules.system_enum import system_analysis
from modules.user_analysis import user_checks
from modules.privesc_scanner import privilege_scan



console=Console()


console.print(
"[+] RootScope Analysis Started",
style="green"
)


sections=[

("SYSTEM ENUMERATION", system_analysis()),

("USER ANALYSIS", user_checks()),

("PRIVILEGE ESCALATION CHECKS", privilege_scan())

]


report=[]


for title,data in sections:


    console.print(
    "\n"+title,
    style="blue"
    )


    report.append(
    f"\n# {title}\n"
    )


    for key,value in data.items():

        output=f"""

## {key}

{value}

"""

        print(output)

        report.append(output)



with open(
"reports/privilege_report.md",
"w"
) as file:

    file.write(
    "# RootScope Linux Privilege Report\n"
    )


    file.write(
    f"\nGenerated: {datetime.now()}\n"
    )


    for item in report:

        file.write(item)


console.print(
"[+] Report Generated",
style="green"
)
