def gen_ports(start_port,end_port):
   

    if not (1 <= start_port <= 65535 and 1 <= end_port <= 65535):
        print("Error: Ports must be between 1 and 65535")
        return []

    if start_port > end_port:
        print("Error: Start port cannot be greater than end port")
        return []

    ports = list(range(start_port, end_port + 1))

    return ports

