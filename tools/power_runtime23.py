# Main.OnTimer is exclusively the native idle power-save test, not the game heartbeat.
# Disable entry, close an existing save view via its own disposal/restore path.
a=IL();a.add(b'\x14'+op(0x28,0x2b000012)+b'\x14'+op(0x28,0x0a000051));a.jump(0x3a,'done');a.add(b'\x14'+op(0x28,0x2b000012)+op(0x6f,0x0a0000ba));a.mark('done');a.add(b'\x2a')
methods.append((0x3bfc,1048576,a.finish(),0))
methods.append((0x145b6c,1048576,b'\x2a',0))
methods.append((0x1459e8,1048576,b'\x02'+op(0x6f,0x0a0000ba)+b'\x2a',0))
