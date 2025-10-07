from pwn import *
import sys

nums = [0x01010101, 0x01010101, 0x01010101, 0x01010101, 0x1dd905e8]

pay = b''
for n in nums:
    pay += p32(n)

sys.stdout.buffer.write(pay)
