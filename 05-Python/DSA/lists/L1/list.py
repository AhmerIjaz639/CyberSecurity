blacklist = {"192.168.1.50", "10.10.14.99", "185.220.101.5"}

target_ip = "10.10.14.99"

if target_ip in blacklist:
    print("[ALERT] Malicious IP detected!")
else:
    print("[OK] Clean IP")