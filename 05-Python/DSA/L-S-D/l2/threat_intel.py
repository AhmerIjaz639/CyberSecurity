def threat_watcher(logs,threatlogs):
    for log in logs:
        ip=log.split(" ")
        word=ip[-1]
        if word in threatlogs:
            r=print("[alert] Block ip : {word} ")
            return r 
        else:
            r=print("[Clean] safe ip : {word}")
            return r        
    


threat_feed = {"185.220.101.5", "45.33.32.156", "10.10.14.99"}

sample_logs = [
    "Failed login from 192.168.1.20",
    "Accepted SSH for root from 10.10.14.99",
    "Failed password from 185.220.101.5",
    "Connection closed by 172.16.1.1"
]

print(" ----------------------- ")
threat_watcher(sample_logs,threat_feed)
