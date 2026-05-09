import whois
from datetime import datetime
import time

INPUT_FILE = "domains.txt"

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
OUTPUT_FILE = f"available_domains_{timestamp}.txt"

# LOAD DOMAINS
with open(INPUT_FILE, "r") as f:
    domains = [line.strip().lower() for line in f if line.strip()]

print(f"\n[+] Loaded {len(domains)} domains\n")

available_domains = []

for domain in domains:

    try:

        w = whois.whois(domain)

        # AVAILABLE DOMAIN
        if not w.domain_name:

            print(f"[AVAILABLE] {domain}")
            available_domains.append(domain)

        else:

            print(f"[TAKEN] {domain}")

    except Exception:

        # Whois error usually means domain available
        print(f"[AVAILABLE] {domain}")
        available_domains.append(domain)

    time.sleep(1)

# SAVE RESULTS
with open(OUTPUT_FILE, "w") as f:

    for domain in available_domains:
        f.write(domain + "\n")

print("\n===================================")
print(f"[+] Saved {len(available_domains)} available domains")
print(f"[+] File: {OUTPUT_FILE}")
print("===================================")
