# COMP2152 - Term Project
# Jenifa Joseph (101571040)
# Vunerability: Anonymous FTP Access

"========================================================================"
"Vulnerability: Anonymous FTP Access"
"========================================================================"

import socket

target = "ftp.0x10.cloud"
port = 2121

try:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(2)
    result = sock.connect_ex((target, port))
    if result == 0:
        print(f"\n[!] VULNERABILITY FOUND")
        print(f"Port {port} (FTP) is OPEN on {target}")
        print(f"FTP allows anonymous access, which can be a security risk.")
    else:
        print(f"\n[OK] Port {port} is closed on {target}")  
    sock.close()   
except Exception as e:
    print(f"ERROR: {e}")     



