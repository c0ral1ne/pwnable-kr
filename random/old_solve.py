import argparse
from pwn import *

_p = argparse.ArgumentParser()
_p.add_argument('-d', action="store_true")
_p.add_argument('-r', action="store_true")
args = _p.parse_args()

context.terminal = ['tmux', 'splitw', '-v', '-p', '90']

PROG = './random'
elf = ELF(PROG)
libc = elf.libc
gdb_script = ''

def start():
    if args.r:
        _ssh = ssh('random', 'pwnable.kr', 2222, 'guest')
        return _ssh.process('random')
    elif args.d:
        return gdb.debug(PROG, gdb_script)
    else:
        return process(PROG)

### ------------------ EXPLOIT ------------------ ###

r = start()

rand = 0x6b8b4567
key = rand ^ 0xdeadbeef

r.sendline(str(key))

r.interactive()
# Mommy, I thought libc random is unpredictable...
