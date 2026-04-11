# COMP2152 Term Project
# Jenifa Joseph (101571040)
# Vulnerability: DNS Zone Transfer (AXFR) is enabled and should be restricted!

import urllib.request

url = "https://dns.0x10.cloud/records"

try:
    print(f"Checking: {url}")
    response = urllib.request.urlopen(url, timeout=5)
    html = response.read().decode('utf-8', errors='ignore')
    print(f"Status: {response.status}")

    if "Zone transfer (AXFR)" in html:
        print("VULNERABILITY: DNS Zone Transfer (AXFR) is enabled!")
        print("Risk: Attackers can obtain internal hostnames and private IP addresses.")
    else:
        print("OK: No DNS Zone Transfer found.")

except Exception as e:
    print(f"Error: {e}")

print ("Scan complete!")