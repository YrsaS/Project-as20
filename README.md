# Project-as20
Project repository for rockyouchecker.py
## Description
This script was created as a project for the Applied Script course at FSH. It is designed as a security tool that lets users quickly check whether a password appears in a specified wordlist.

## Disclaimer
Do not use this script for malicious purposes or to test passwords without authorisation. The author does not endorse or accept responsibility for misuse.

## Prerequisites
This script was written for Kali Linux and uses the standard location of the `rockyou.txt` wordlist in Kali Linux.

It should work on any Linux system with Python 3 installed, as long as `wordlist_path` points to the location of `rockyou.txt`.

Before running the script, unzip `rockyou.txt` in `/usr/share/wordlists`.

## How to Use
1. Clone or download the script on a Linux system.
2. Make sure `rockyou.txt` is unzipped. If you are not using Kali Linux, update `wordlist_path` to point to the file’s location.
3. Make sure Python 3 is installed.
4. Open a terminal and run the script with: `python3 rockyouchecker.py`
5. Enter the password you want to check.

## Command-Line Options
- `--help`: Displays information about the script and its available options, then exits.
- `--version`: Displays the script’s version number, then exits.

Run either option from a terminal:

python3 rockyouchecker.py --help

python3 rockyouchecker.py --version

## What it looks like:
![demo.png](demo.png)
