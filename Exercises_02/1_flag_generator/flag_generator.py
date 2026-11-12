#!/usr/bin/env python3

"""
Cybersecurity Principles and Practices (UniPD)
Martin Rosso 2026/27
"""

import ctypes
import os
import platform
import re
import shutil
import subprocess
import sys
from time import sleep



PYTHON_INSTALLED = False
PYTHON_VERSION = None
PYTHON_CHECK = None

DOCKER_INSTALLED = False
DOCKER_VERSION = None

SYS_ARCHITECTURE = None
OS_NAME = None
OS_VERSION = None
HW_VIRT_SUPPORTED = None
HW_VIRT_ENABLED = None
HW_VIRT_CHECK = None


VIRTUALBOX_INSTALLED = False
VIRTUALBOX_VERSION = None
VIRTUALBOX_EXECUTABLE = None
VIRTTUALBOX_CHECK = None



# ============================================================
# Utility functions
# ============================================================

def run_command(command, timeout=15):
    """
    Run command and return (return_code, stdout, stderr).
    Return (None, "", "") on error
    """
    try:
        result = subprocess.run(command,
                                stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE,
                                text=True,
                                timeout=timeout,
                                stdin=subprocess.DEVNULL,
                                )
        ret = result.returncode
        stdout = result.stdout.strip()
        stderr = result.stderr.strip()

    except (OSError, subprocess.SubprocessError):
        ret = None
        stdout = ""
        stderr = ""
    return (ret, stdout, stderr)


def detect_python(passing_ver=(3, 10)):
    """
    Check current python interpreter
    """
    global PYTHON_INSTALLED
    global PYTHON_VERSION
    global PYTHON_CHECK

    # This is a python program
    # Probbably run with default interpreter
    # we just chekc the version and exit
    current_version = platform.python_version_tuple()

    PYTHON_VERSION = ".".join(current_version[0:2])
    PYTHON_CHECK = tuple(int(v) for v in current_version[0:2]) >= passing_ver


def detect_docker():
    global DOCKER_INSTALLED
    global DOCKER_VERSION

    docker = shutil.which("docker")
    try:
        ret, stdout, _ = run_command([docker, "--version"])

        if ret !=0 or stdout is None:
            DOCKER_INSTALLED = False
            DOCKER_VERSION = 0
        else:
            DOCKER_INSTALLED = True
            DOCKER_VERSION = stdout.split()[-1]
        pass
    except TypeError:
        DOCKER_INSTALLED = False
        DOCKER_VERSION = 0


def detect_architecture():
    global SYS_ARCHITECTURE

    SYS_ARCHITECTURE = platform.machine().casefold()
    
    match SYS_ARCHITECTURE:
        case "x86_64" | "amd64" | "x64":
            SYS_ARCHITECTURE = "x86_64"
        case "x86":
            SYS_ARCHITECTURE = "x86"
        case "aarch64" | "arm64":
            SYS_ARCHITECTURE = "arm64"
        case "armv7l" | "armv7" | "arm":
            SYS_ARCHITECTURE = "arm32"
        # case_:
        #     ARCHITECTURE = ARCHITECTURE


def detect_os():
    global OS_NAME
    global OS_VERSION

    OS_NAME = platform.system()
    OS_VERSION = platform.release()

    if OS_NAME == "Windows":
        OS_NAME = "Windows"
        OS_VERSION = platform.win32_ver()[0] or OS_VERSION

    elif OS_NAME == "Darwin":
        OS_NAME = "macOS"

        # platform.mac_ver() obv. only exists o macos
        mac_version = platform.mac_ver()[0] or OS_VERSION

    elif OS_NAME == "Linux":
        OS_NAME = "Linux"
        OS_VERSION = platform.win32_ver()[0] or OS_VERSION

        # only availalbe on modern freedesktop supported distros
        try:
            info = platform.freedesktop_os_release()
            name = info.get("PRETTY_NAME")
            version = info.get("VERSION_ID")

        except (AttributeError, OSError):
            OS_NAME = name or OS_NAME
            OS_VERSION = version_id or OS_VERSION
            
    else:
        OS_NAME = patform.system() or "Unknown"
        OS_VERSION = platform.release()


def detect_virtualbox():
    global VIRTUALBOX_INSTALLED
    global VIRTUALBOX_VERSION
    global VIRTUALBOX_CHECK

    candidates = []

    # First try PATH.
    vboxmanage = shutil.which("VBoxManage")

    if vboxmanage:
        
        ret, stdout, _ = run_command([vboxmanage, "--version"])
        if ret == 0:
            VIRTUALBOX_INSTALLED = True
            VIRTUALBOX_VERSION = stdout.split()[-1]
            VIRTUALBOX_CHECK = True
        else:
            VIRTUALBOX_INSTALLED = False
            VIRTUALBOX_VERSION = stdout.split()[-1]
            VIRTUALBOX_CHECK = True
    else:
        VIRTUALBOX_INSTALLED = False
        VIRTUALBOX_VERSION = 0
        VIRTUALBOX_CHECK = False


def detect_hardware_virtualization():
    global HW_VIRT_SUPPORTED
    global HW_VIRT_ENABLED

    system = platform.system
    
    # Windows
    if OS_NAME.casefold() == "windows":
        ret, stdout, stderr = run_command(["systeminfo"],timeout=20)

        text = (stdout + "\n" + stderr).lower()

        if "virtualization enabled in firmware: yes" in text:
            HW_VIRT_SUPPORTED = True
            HW_VIRT_ENABLED = True
            return

        if "virtualization enabled in firmware: no" in text:
            HW_VIRT_SUPPORTED = True
            HW_VIRT_ENABLED = False
            return

        # Newer Windows systems may expose Hyper-V info differently.
        if "a hypervisor has been detected" in text:
            HW_VIRT_SUPPORTED = True
            HW_VIRT_ENABLED = True
            return

    # macOS
    elif OS_NAME.casefold() == "macos":
        # kern.hv_support reports whether the hardware supports
        # Apple's hypervisor functionality.
        return_code, stdout, stderr = run_command(
            ["sysctl", "-n", "kern.hv_support"]
        )

        if return_code == 0:
            value = stdout.strip()

            if value == "1":
                HW_VIRT_SUPPORTED = True

                # macOS generally does not expose a simple
                # "BIOS virtualization enabled" state because
                # Apple controls the platform firmware.
                HW_VIRT_ENABLED = True
                return

            elif value == "0":
                HW_VIRT_SUPPORTED = False
                HW_VIRT_ENABLED = False
                return

    # Linux
    elif OS_NAME.casefold() == "linux":
        # First check CPU flags.
        return_code, stdout, stderr = run_command(["lscpu"])

        text = (stdout + "\n" + stderr).lower()

        if "virtualization:" in text:
            HW_VIRT_SUPPORTED = True

            if "vt-x" in text or "amd-v" in text:
                HW_VIRT_ENABLED = True
                return

        # Fall back to CPU flags.
        return_code, stdout, stderr = run_command(
            ["grep", "-E", "vmx|svm", "/proc/cpuinfo"]
        )

        if return_code == 0 and stdout.strip():
            HW_VIRT_SUPPORTED = True
            HW_VIRT_ENABLED = True
            return

    # Unknown
    else:
        HW_VIRT_SUPPORTED = None
        HW_VIRT_ENABLED = None
    pass



def detect_system():
    detect_architecture()
    detect_os()
    detect_python()
    detect_virtualbox()
    detect_hardware_virtualization()
    detect_docker()


def print_flag(line_count=0):
    flag = "_".join(["Flags_can_be_cryptic",
                     SYS_ARCHITECTURE.replace("_", ""), OS_NAME[0:3] + OS_VERSION,
                     "Flags",
                     "py" + ("pass" if PYTHON_CHECK else "WARN") + str(PYTHON_VERSION).replace(".", ""),
                     "doc" + ("pass" if DOCKER_INSTALLED else "WARN") + str(DOCKER_VERSION),
                     "virt" + ("1" if VIRTUALBOX_INSTALLED else "0") + ("1" if HW_VIRT_SUPPORTED else "0") + ("1" if HW_VIRT_ENABLED else "0"),
                     ])
    flag = "SPRITZ{" + str(flag) + "}"
    dummy = "Wrong line.\n"
    print(dummy * line_count + flag + "\n" + dummy * line_count)



if __name__ == "__main__":
    print("Starting flag generator")
    is_confirmed = input("Do you want to generate a flag? (Yes/No): ")
    if is_confirmed.casefold() == "yes":
        print(f"Generating flag...")
        sleep(2)
        detect_system()
        print_flag()
    elif is_confirmed.casefold() == "no":
        print("Aborting.\nYou know that your goal is to get the flag, right?")
    else:
        print("Aborting.\nType YES or NO.")
