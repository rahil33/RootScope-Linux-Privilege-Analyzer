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

        return "Permission Required"



def user_checks():

    findings={}


    findings["Current Privileges"]=execute(
        "sudo -l"
    )


    findings["System Users"]=execute(
        "cat /etc/passwd | cut -d ':' -f1"
    )


    findings["Groups"]=execute(
        "groups"
    )


    return findings
