threat_intel = {
    "malicious_ips": {"192.168.1.100", "45.33.32.156", "185.220.101.5"},
    "malicious_domains": {"malware-drop.com", "c2-server.net", "phish-bank.org"}
}

def matcher(logs,threat):
    
   
    for log in logs:
        indicator=log.split(" ")[-1]
        if indicator in threat.values():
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

result={
        "detected":{},
        "clean":{}
    }


print(" ============ IOC Report =================")
print(f"[!] THREATS DETECTED  ({result['detected'].items})\n {result["detected"]} ")

print(f"[+] CLEAN TRAFFIC  ({result['clean'].items}) ")