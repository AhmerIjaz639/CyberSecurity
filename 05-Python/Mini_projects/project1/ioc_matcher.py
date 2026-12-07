
threat_intel = {
    "malicious_ips": {"192.168.1.100", "45.33.32.156", "185.220.101.5"},
    "malicious_domains": {"malware-drop.com", "c2-server.net", "phish-bank.org"}
}


def matcher(logs, threat):

    for log in logs:
        indicator = log.split(" ")[-1]
        found = False

        for indicators in threat.values():
            if indicator in indicators:
                found = True
                break

        if found:
            result["detected"].append(indicator)
        else:
            result["clean"].append(indicator)


traffic_logs = [
    "DNS query for google.com",
    "Inbound connection from 185.220.101.5",
    "DNS query for malware-drop.com",
    "Outbound connection to 142.250.190.46",
    "DNS query for c2-server.net",
    "Inbound connection from 192.168.1.50"
]


result = {
    "detected": [],
    "clean": []
}

matcher(traffic_logs, threat_intel)

print("============ IOC REPORT ============")
print(f"[!] THREATS DETECTED ({len(result['detected'])})")
print(result["detected"])

print(f"\n[+] CLEAN TRAFFIC ({len(result['clean'])})")
print(result["clean"])
