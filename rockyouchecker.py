#!/usr/bin/env python3

from getpass import getpass
from pathlib import Path
import argparse 
import platform

print("Y" * 91)
banner = r"""______ _____ _____  _   ____   _______ _   _ _____  _   _  _____ _____  _   __ ___________ 
| ___ \  _  /  __ \| | / /\ \ / /  _  | | | /  __ \| | | ||  ___/  __ \| | / /|  ___| ___ \
| |_/ / | | | /  \/| |/ /  \ V /| | | | | | | /  \/| |_| || |__ | /  \/| |/ / | |__ | |_/ /
|    /| | | | |    |    \   \ / | | | | | | | |    |  _  ||  __|| |    |    \ |  __||    / 
| |\ \\ \_/ / \__/\| |\  \  | | \ \_/ / |_| | \__/\| | | || |___| \__/\| |\  \| |___| |\ \ 
\_| \_|\___/ \____/\_| \_/  \_/  \___/ \___/ \____/\_| |_/\____/ \____/\_| \_/\____/\_| \_|
"""
PINK = "\033[95m"
RESET = "\033[0m"
print(PINK + banner + RESET)
print("Y" * 91)
print()


#This script was made as a project for the course Applied Script @ FSH.
#The script is designed as a security tool that lets users quickly check whether a password appears in the specified wordlist.

#DISCLAIMER: It must not be used with malicious intent or to test passwords without authorisation; the author does not endorse or accept responsibility for misuse.

#Before you run this script you must unzip the rockyou.txt file in /usr/share/wordlists.
#This script was written for Kali Linux and it refers to the standard location of the rockyou-wordlist in Kali Linux. 
#The script should work on any linux system with python3 installed as long as the wordlist_path refers to a location where rockyou.txt can be found.
VERSION="1.0.6"
wordlist_path = Path ("/usr/share/wordlists/rockyou.txt")
def require_linux():
    if platform.system() != "Linux":
        print("This script requires Linux. Please switch to a Linux system.")
        raise SystemExit(1)
parser = argparse.ArgumentParser(
    description="This script checks whether a password appears in the wordlist rockyou.txt. Enter the password you want to check and press enter. Check the README.md file for more information."
)

parser.add_argument(
    "--version",
    action="version",
    version=f"%(prog)s {VERSION}",
)
parser.parse_args()
print(
    "Disclaimer: Do not use this script for malicious purposes or to test "
    "passwords without authorisation.\n"
    "The author does not endorse or accept responsibility for misuse.\n"
    "This check only compares your password against the local "
    "rockyou.txt wordlist. It does not determine whether your password is "
    "otherwise secure."
)



password = getpass ("Enter a password to check ")

if password == "":
    print("Nothing has been entered, please enter something.")
    raise SystemExit
try: 
    with wordlist_path.open("r", encoding="utf+8") as file:
      found = any (
        line.rstrip ("\r\n") == password
        for line in file 
    )


    if found:
        print("Yes! The password is in the wordlist rockyou.txt. You must choose a different password!")
    else:
        print("No! The password is not in the wordlist rockyou.txt.")
except FileNotFoundError:
    print(f"Could not find the wordlist: {wordlist_path} Please check whether the file rockyou.txt.gz needs to be unzipped."  )
except UnicodeDecodeError:
    print(
        f"Could not read {wordlist_path} as UTF-8. "
        "Please make sure the list file is saved and read as UTF-8."
    )
