# COMP2152 - Term Project
# Jenifa Joseph (101571040)
# Vunerability: Directory Listing (Exposed Files and Directories)

"========================================================================"
"Vulnerability: Directory Listing (Exposed Files and Directories)"
"========================================================================"

import urllib.request

url = "https://files.0x10.cloud/"

try: 
    print(f"Checking: {url}")
    response = urllib.request.urlopen(url, timeout=5)
    html = response.read().decode('utf-8', errors='ignore')
    print(f"Status: {response.status}")

    if "Index of" in html:
        print("VULNERABILITY: Directory listing is enabled!")
        print("Sensitive files are exposed: .env, config.php, backup/, secret/")
        print("Risk: Attackers can access sensitive information and files.")
    else:
        print("OK: No directory listing found.")

except Exception as e:
    print(f"Error: {e}")            


