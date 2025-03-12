#Write a program to convert bits to megabytes, terabytes and gigabytes.
bits = int(input("Enter amount of bytes : "))
#1 byte = 8 bits
#1 kb = 1024 bytes
#1 mb = 1024 kbs
#1 gb = 1024 mbs
#1 tb = 1024 gbs

kb = 8*1024*bits
mb = 8*1024*bits
gb = 8*1024*bits
tb = 8*1024*bits

print(f"{bits} bits is equal to {kb} Kilobytes, {mb} megabytes, {gb} gigabytes and {tb} terabytes")