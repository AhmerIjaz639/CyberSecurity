log="failed password for root from 192.168.1.1.10"
parts=log.split(" ")
ip=parts[-1]
print(ip)

#now print root

root =parts[-3]
print (root)