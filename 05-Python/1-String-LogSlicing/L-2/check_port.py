def check_port(port):
    if port==443 or port==22:
        return "TRUE"
    else:
        return "False"

print(check_port(443))
print(check_port(80))