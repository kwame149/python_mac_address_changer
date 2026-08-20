import subprocess
import optparse
import re

def get_argument():
    parser = optparse.OptionParser()
    parser.add_option("-i", "--interface", dest="interface", help="interface to change its mac_address")
    parser.add_option("-m", "--mac", dest="new_mac", help="new_mac address")
    (option, argument)= parser.parse_args()
    if not option.interface:
       parser.error(" [-] please specify an interface, use --help for more info.")
    elif not option.new_mac:
        parser.error("[-] please specify a new_mac, use --help for more info.")
    return option


def change_mac(interface, new_mac):
    print("[+]  changing MAC address for " + interface + " to " + new_mac)
    subprocess.call(["ifconfig", interface, "down"])
    subprocess.call(["ifconfig", interface, "hw", "ether", new_mac])
    subprocess.call(["ifconfig", interface, "up"])

def get_current_mac(interface):
    ifconfig_result = subprocess.check_output(["ifconfig",interface], text=True)
    mac_address_search_results = re.search(r"\w\w:\w\w:\w\w:\w\w:\w\w:\w\w", ifconfig_result)

    if mac_address_search_results:
        return mac_address_search_results.group(0)
    else:
        print("[-] no MAC address found")


option= get_argument()

current_mac = get_current_mac(option.interface)
print("Current MAC:  "  +  str(current_mac))

change_mac(option.interface, option.new_mac)

current_mac = get_current_mac(option.interface)
if current_mac == option.new_mac:
    print("MAC address was successfully " + option.new_mac)
else:
    print("Did not get changed")

    





