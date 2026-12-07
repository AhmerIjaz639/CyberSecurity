failed_logins={}

ip="192.168.1.10"

if ip not in failed_logins:
    failed_logins[ip]=1
else:
    failed_logins[ip]+=1
print(failed_logins)