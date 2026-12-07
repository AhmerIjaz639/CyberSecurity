def threat_watcher(logs, threatlogs):
    for log in logs:
        ip = log.split()[-1]

        if ip in threatlogs:
            print(f"[alert] Block IP: {ip}")
        else:
            print(f"[Clean] Safe IP: {ip}")


threat_feed = {"185.220.101.5", "45.33.32.156", "10.10.14.99"}

sample_logs = [
    "Failed login from 192.168.1.20",
    "Accepted SSH for root from 10.10.14.99",
    "Failed password from 185.220.101.5",
    "Connection closed by 172.16.1.1"
]

print(" ----------------------- ")
threat_watcher(sample_logs,threat_feed)
