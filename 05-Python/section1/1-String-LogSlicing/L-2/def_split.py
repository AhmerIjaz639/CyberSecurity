def extract_attacker_ip(log_line):
    words=log_line.split(" ")
    ip=words[3]
    return ip 
log1 = "Connection closed by 10.10.14.5 port 22"
log2 = "Failed login from 192.168.1.200 port 445"

print("IP 1:", extract_attacker_ip(log1))
print("IP 2:", extract_attacker_ip(log2))