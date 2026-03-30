# COMP2152 - Term Project
# Jenifa Joseph (101571040)
# Vunerability: Debug Information Exposure

"================================================================================================="
"Vulnerability: Debug Information Exposure"
"================================================================================================="

import urllib.request

url = "https://dev.0x10.cloud/error"

try:
    print(f"Checking {url}")

    response = urllib.request.urlopen(url, timeout=5)
    html = response.read().decode('utf-8', errors='ignore')

    print(f"Status: {response.status}")

    if "Traceback" in html and "SECRET_KEY" in html:
        print("Vulnerability: Debug mode is exposing sensitive information!")
        print("Risk: Attackers can access detailed error messages that may contain sensitive information" \
        " such as secret keys, database credentials, or internal server paths.")
    else:
        print("No debug information exposure detected.")

except Exception as e:
    print(f"Error: {e}")            