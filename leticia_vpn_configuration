# GROUP TERM PROJECT - COMP 2152
# LETICIA RODRIGUES (101559381)
# Public exposure of VPN configuration and internal network details


import urllib.request

url = "https://vpn.0x10.cloud/"

try:
    # Request the page and read its content
    response = urllib.request.urlopen(url)
    content = response.read().decode()

    print("Checking VPN page...\n")

    # Check for exposed VPN instructions
    if "openvpn" in content.lower():
        
        print("VPN instructions found")

    # Check for exposed internal network information
    if "10.0.0.0" in content or "192.168.1.0" in content:
        print("Internal network information exposed")

    # Check for exposed OpenVPN configuration
    if "client" in content and "proto udp" in content:
        print("OpenVPN configuration file exposed")

    # Final result
    print("\nVULNERABILITY: Sensitive VPN configuration publicly accessible!")

except Exception as e:
    print("Error:", e)