raw_port="ssh"
try:
    port_numer=int(raw_port)
    print(f"[+] scanning port : {port_numer}")
except ValueError:
    print(f"[-] error : '{raw_port}' is not a valid numerical port number skipping ...")


print("[*] Script continues running without crashing!")