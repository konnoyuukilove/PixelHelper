# Read only: export the current native 6x5 board. No click or purchase RPC.
TREASURE98_RVAS=(0xbf3ff,)
for rv in TREASURE98_RVAS:
 assert not any(row[0]==rv for row in methods)
 methods.append((rv,0,code(rv),0))
def treasure_export98(closing=False):
 if closing:return s14('treasure_path')+s14('empty')+op(0x28,write_token)
 a=IL();a.add(s14('treasure_enable_path')+op(0x28,0x0a0000e1));a.jump(0x39,'done')
 a.add(s14('treasure_enable_path')+op(0x28,0x0a0000d9)+op(0x28,0x0a00017f)+now14());a.jump(0x3e,'done')
 data=b'\x02'+op(0x7b,0x04004304)
 a.add(data);a.jump(0x39,'done')
 dic=data+op(0x6f,0x06005aed)
 a.add(dic);a.jump(0x39,'done')
 fields=[s14('treasure_header'),str28(data+op(0x6f,0x060059a5)),s14('newline'),str28(data+op(0x6f,0x06005aef)),s14('newline'),str28(now14(),'Int32')]
 for pos in range(30):
  grid=dic+i16(pos)+op(0x6f,0x0a00145f)
  fields += [s14('newline'),str28(grid+op(0x6f,0x0600216b))]
  for getter in [0x0600216d,0x0600216f,0x06002171,0x06002173]:fields += [s14('treasure_sep'),str28(grid+op(0x6f,getter))]
 fields += [s14('treasure_end')]
 a.add(s14('treasure_path')+join28(*fields)+op(0x28,write_token))
 a.mark('done');return a.finish()
