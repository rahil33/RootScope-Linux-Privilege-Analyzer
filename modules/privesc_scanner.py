import subprocess


def execute(command):

    try:

        return subprocess.check_output(
        command,
        shell=True,
        text=True,
        stderr=subprocess.DEVNULL
        )

    except:

        return "None"



def privilege_scan():

    results={}


    results["SUID Binaries"]=execute(
        "find / -perm -4000 -type f 2>/dev/null"
    )


    results["Writable Directories"]=execute(
        "find / -writable -type d 2>/dev/null | head"
    )


    results["Cron Jobs"]=execute(
        "cat /etc/crontab"
    )


    results["Capabilities"]=execute(
        "getcap -r / 2>/dev/null"
    )


    return results
