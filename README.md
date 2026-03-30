# COMP2152 — Term Project: CTF Bug Bounty

## Team Name
## Bug Bounty Squad
Team _______

## Team Members

| Member | Vulnerability Found | Branch Name |
|--------|-------------------|-------------|
| Jenifa Joseph | Directory Listing / Sensitive File Exposre | jenifa_directory_listing |
| Jenifa Joseph | DNS Zone Transfer (AXFR) Information Exposure | jenifa_dns_zone_transfer |
| Jenifa Joseph | Debug Mode Information Disclosure | jenifa_debug_exposure |
| Beatriz Ferreira | _______ | _______ |
| Leticia Rodrigues | _______ | _______ |
| Ricardo Lima | Insecure Direct Object Reference (IDOR) on /users endpoint | ricardo_idor_users |
| Daniel Alvarez | _______ | _______ |

## Videos

Each team member records a short video (max 3 minutes) explaining their vulnerability. Add your YouTube links below:

- Member 1: https://youtube.com/watch?v=_______
- Member 2: https://youtube.com/watch?v=_______
- Member 3: https://youtube.com/watch?v=_______

## Target

- Server: `0x10.cloud` and its subdomains
- Submission: http://submit.0x10.cloud
- Leaderboard: http://ranking.0x10.cloud

## Important: Rate Limit

The server allows **10 requests per second** per IP address. If you send requests too fast, you will get blocked (HTTP 429). Add a small delay between requests:

```python
import time
time.sleep(0.15)  # wait 150ms between requests
```

## Getting Started

1. Look at the three example scripts:
   - `example_http_check.py` — checks if a site uses HTTPS (uses `urllib`)
   - `example_port_check.py` — checks if a port is open (uses `socket`)
   - `example_header_check.py` — reads HTTP response headers for info leaks (uses `urllib`)
2. Run all examples: `python3 main.py`
3. Create your own branch: `git checkout -b your_vuln_name`
4. Write a Python script that finds and demonstrates a vulnerability
5. Submit your finding at http://submit.0x10.cloud
6. Merge your branch into master when done

## Rules

- **Python standard library only** — `socket`, `urllib`, `ssl`, `json`, `base64`, `time`. No pip packages.
- **Only scan `*.0x10.cloud`** — do not scan any other domain.
- **Respect the rate limit** — 10 requests/second max.
