

def defect_brute(logs,threshold):
    failed_attempt={}
    for log in logs:
        if "Failed" in log:
            ip=log.split(" ")[-1]
            failed_attempt[ip]=failed_attempt.get(ip,0)+1

    print(failed_attempt)
    for ip,count in failed_attempt.items():
        if count>=threshold:
            print(f"[SOC ALERT] potential brute force from : {ip} Attempts {count}")          
            



logs = [
    "Failed password for root from 192.168.1.50",
    "Accepted password for user from 10.0.0.1",
    "Failed password for admin from 192.168.1.50",
    "Failed password for root from 172.16.0.4",
    "Failed password for test from 192.168.1.50",
    "Failed password for ubuntu from 172.16.0.4"
]

defect_brute(logs,3)
