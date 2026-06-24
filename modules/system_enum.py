import subprocess
import platform


def execute(command):

    try:
        return subprocess.check_output(
            command,
            shell=True,
            text=True,
            stderr=subprocess.DEVNULL
        )

    except:
        return "Not Found"



def system_analysis():

    results={}


    results["Hostname"]=platform.node()


    results["Operating System"]=platform.platform()


    results["Kernel Version"]=platform.release()


    results["Current User"]=execute(
        "whoami"
    )


    results["User Information"]=execute(
        "id"
    )


    return results
