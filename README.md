# Python MAC Address Changer

A learning project built while studying Python alongside cybersecurity on Kali Linux.

## Overview

This script changes the MAC address of a network interface and verifies that the change was successful.

## Features

- Changes a network interface's MAC address.
- Accepts command-line arguments using `optparse`.
- Executes Linux networking commands with `subprocess`.
- Uses regular expressions (`re`) to extract the current MAC address.
- Verifies that the requested MAC address was successfully applied.

## Technologies Used

- Python
- Kali Linux
- `subprocess`
- `optparse`
- `re` (Regular Expressions)
- Linux `ifconfig`

## Example Usage

```bash
sudo python3 address_changer.py -i eth0 -m 00:11:22:33:44:55
```

## What I Learned

- Working with command-line arguments.
- Running Linux commands from Python.
- Using regex to extract data.
- Understanding bytes vs strings (`text=True`).
- Verifying changes instead of assuming they worked.

> This project was created for learning purposes in authorized environments.
