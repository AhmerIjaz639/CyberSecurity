log="failed password for root from 192.168.1.1.10"
parts=log.split(" ")
ip_add=parts[-1]
print(ip_add)

#now print root

root =parts[-3]
print (root)

ip="192.168.1.1:443"
ip_split=ip.split(":")
print(ip_split)