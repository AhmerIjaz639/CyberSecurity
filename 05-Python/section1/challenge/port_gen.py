def gen_ports(start_port,end_port):
   

    if start_port>=end_port:
        print(" !!! ERROR ..start range is bigger than end ")
        return []
    else:
        return list(range(start_port,end_port))

print(gen_ports(40,50))    