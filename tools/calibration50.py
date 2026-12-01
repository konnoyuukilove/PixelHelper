# Calibration uses the game's existing selection border, not inferred row coordinates.
CAL50_RVA=0x12f05c
methods.append((CAL50_RVA,0,code(CAL50_RVA),0))
def calibration50(a,top,q):
 save14(a,'ore_mark_want50',b'\x16')
 a.add(s14('ore_mark_path50')+op(0x28,0x0a0000e1));a.jump(0x39,q+'_markread')
 ore_text49(a,'ore_mark_text50',s14('ore_mark_path50')+op(0x28,0x0a0000d9))
 get14(a,'ore_mark_text50');a.add(op(0x28,0x0a000290));a.jump(0x3a,q+'_markread')
 save14(a,'ore_mark_want50',s14('ore_mark_text50')+op(0x28,0x06004ec0)+op(0x28,0x0a00017f))
 num14(a,'ore_mark_want50');a.add(b'\x16');a.jump(0x3c,q+'_markread');save14(a,'ore_mark_want50',b'\x16')
 a.mark(q+'_markread');num14(a,'ore_mark_want50');num14(a,'ore_mark50');a.jump(0x3b,q+'_marked')
 save14(a,'ore_mark50',read17('ore_mark_want50'))
 a.add(top+op(0x7b,0x400464d)+op(0x6f,0x0a0007d6))
 ore_file49(a,'ore_mark_receipt50',str28(read17('ore_mark50'),'Int32'))
 a.mark(q+'_marked');num14(a,'ore_mark50');a.jump(0x3a,q+'_release')
def calibration_border50():
 a=IL();exists(a,2097152);a.jump(0x39,'native');num14(a,'ore_mark50');a.jump(0x39,'native')
 grid=b'\x02'+op(0x7b,0x400464e)+op(0x6f,0x06006140)
 a.add(grid);a.jump(0x39,'none');a.add(b'\x03\x16');a.jump(0x3f,'none');a.add(b'\x03'+grid+op(0x6f,ORE48_LIST[0]));a.jump(0x3c,'none')
 item=grid+b'\x03'+op(0x6f,ORE48_LIST[1]);a.add(item);a.jump(0x39,'none');a.add(item+op(0x6f,0x06002be3));num14(a,'ore_mark50');a.add(b'\xfe\x01\x2a')
 a.mark('none');a.add(b'\x16\x2a');a.mark('native');return a.finish()
