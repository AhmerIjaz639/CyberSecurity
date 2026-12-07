logs = [
    "Connection from 192.168.1.10",
    "Connection from 10.10.14.99",
    "Connection from 172.16.0.4"
]

for log in logs:
    words = log.split(" ")
    ip = words[-1]
    print("Checking IP:", ip)