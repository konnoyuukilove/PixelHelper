# ACK-confirmed manual demonstrations; all game reads stay on the native main thread.
def ore_snapshot53(a,top,grid,q,full=False):
 # Build a bounded, immutable snapshot; indices retain native GridList identity.
 a.add(grid);a.jump(0x39,q+'_release')
 snap=top+op(0x7b,0x400464d)+op(0x6f,0x0a0014d5)
 save14(a,'ore_snap49',snap)
 nums=[ORE48_DATA+op(0x6f,0x06006136),snap,top+op(0x7b,0x4004650)]
 nums += [i16(i)+op(0x28,0x06004e35)+b'\x69' for i in [1026,1028,1029]]
 ore_text49(a,'ore_map49',join28(*sum(([str28(v,'Int32'),s14('ore_comma49')] for v in nums[:-1]),[]),str28(nums[-1],'Int32'),s14('newline')))
 # Include six rows above the visible top and twelve below, never unbounded history.
 if full:a.add(b'\x16\x0a')
 else:
  a.add(snap+i16(6)+b'\x59'+i16(6)+b'\x5a\x0a');a.add(b'\x06\x16');a.jump(0x3c,q+'_startok');a.add(b'\x16\x0a');a.mark(q+'_startok')
 a.mark(q+'_maploop');a.add(b'\x06'+grid+op(0x6f,ORE48_LIST[0]));a.jump(0x3c,q+'_mapdone')
 if full:a.add(b'\x06'+i16(2048));a.jump(0x3c,q+'_mapdone')
 else:
  a.add(b'\x06');num14(a,'ore_snap49');a.add(i16(12)+b'\x58'+i16(6)+b'\x5a');a.jump(0x3c,q+'_mapdone')
 it=grid+b'\x06'+op(0x6f,ORE48_LIST[1]);a.add(it);a.jump(0x39,q+'_mapnext')
 fields=[b'\x06',it+op(0x6f,0x06002bdd),it+op(0x6f,0x06002bdf),it+op(0x6f,0x06002be3),it+op(0x6f,0x06002be5)]
 ore_text49(a,'ore_map49',join28(s14('ore_map49')+op(0x28,0x06004ec0),*sum(([str28(v,'Int32'),s14('ore_comma49')] for v in fields[:-1]),[]),str28(fields[-1],'Int32'),s14('newline')))
 a.mark(q+'_mapnext');a.add(b'\x06\x17\x58\x0a');a.jump(0x38,q+'_maploop');a.mark(q+'_mapdone')

def record_manual53(a,req):
 a.add(s14('record_path53')+op(0x28,0x0a0000e1));a.jump(0x39,'record53_skip')
 save14(a,'record_tool53',req+op(0x6f,0x06002c1a));save14(a,'record_index53',req+op(0x6f,0x06002c1c));save14(a,'record_grid53',req+op(0x6f,0x06002c18))
 save14(a,'record_stage53',b'\x16');a.add(op(0x28,RECORD53_TOKEN));a.mark('record53_skip')
def record_commit53(a):
 num14(a,'record_wait53');a.jump(0x39,'commit53_skip')
 a.add(b'\x04'+op(0x6f,0x06002c29));num14(a,'record_grid53');a.jump(0x40,'commit53_skip')
 a.add(b'\x04'+op(0x6f,0x06002c31));num14(a,'record_index53');a.jump(0x40,'commit53_skip')
 save14(a,'record_stage53',b'\x17');a.add(op(0x28,RECORD53_TOKEN));a.mark('commit53_skip')
def build_record53():
 a=IL();start=len(a.code);num14(a,'record_stage53');a.jump(0x3a,'commit')
 save14(a,'record_wait53',b'\x16')
 a.add(s14('record_path53')+op(0x28,0x0a0000e1))
 a.jump(0x39,'leave')
 top=op(0x28,0x06004edd)+op(0x75,type18('MineWindow'));a.add(top);a.jump(0x39,'leave')
 grid=ORE48_DATA+op(0x6f,0x06006140)
 ore_snapshot53(a,top,grid,'capture53')
 num14(a,'record_index53');a.add(b'\x0a\x06\x16');a.jump(0x3f,'leave');a.add(b'\x06'+grid+op(0x6f,ORE48_LIST[0]));a.jump(0x3c,'leave')
 it=grid+b'\x06'+op(0x6f,ORE48_LIST[1]);a.add(it);a.jump(0x39,'leave');a.add(it+op(0x6f,0x06002bdd));num14(a,'record_grid53');a.jump(0x40,'leave')
 inc14(a,'record_seq53')
 # Numeric session key is created by the helper once per recording session.
 ore_text49(a,'record_frame53',join28(s14('event_start53'),s14('record_path53')+op(0x28,0x0a0000d9),s14('ore_colon49'),str28(read17('record_seq53'),'Int32'),s14('ore_comma49'),str28(read17('record_tool53'),'Int32'),s14('ore_comma49'),str28(read17('record_index53'),'Int32'),s14('ore_comma49'),str28(read17('record_grid53'),'Int32'),s14('newline'),str28(now14(),'Int32'),s14('newline'),s14('ore_map49')+op(0x28,0x06004ec0),s14('ore_end49'),s14('event_end53')))
 save14(a,'record_error53',b'\x16');save14(a,'record_wait53',b'\x17');a.jump(0x38,'leave')
 a.mark('capture53_release');a.jump(0x38,'leave')
 a.mark('commit');num14(a,'record_wait53');a.jump(0x39,'leave')
 a.add(s14('events_path53'));get14(a,'record_frame53');a.add(op(0x28,append20_token));save14(a,'record_wait53',b'\x16')
 a.mark('leave');a.jump(0xdd,'done');end=len(a.code)
 hs=len(a.code);a.add(b'\x26');save14(a,'record_error53',b'\x17');save14(a,'record_wait53',b'\x16');a.jump(0xdd,'done');he=len(a.code)
 a.mark('done');a.add(b'\x2a');c=a.finish();raw=bytearray(struct.pack('<HHII',0x301b,16,len(c),0x11000002)+c);raw+=b'\0'*((-len(raw))%4);raw+=bytes([0x41,28,0,0])+struct.pack('<6I',0,start,end-start,hs,he-hs,0x01000029);return bytes(raw)

# Snapshot the currently received segment once per hundred-layer boundary,
# list change or explicit reconnect. Never scan the entire list every frame.
def full_snapshot56(a,top,grid,q):
 skip=q+'_full_done56';a.add(grid);a.jump(0x39,skip);a.add(grid+op(0x6f,ORE48_LIST[0]));a.jump(0x39,skip)
 ore_text49(a,'full_key_now56',join28(str28(ORE48_DATA+op(0x6f,0x06006136)+i16(100)+b'\x5b','Int32'),s14('ore_comma49'),str28(grid+op(0x6f,ORE48_LIST[0]),'Int32'),s14('ore_comma49'),str28(grid+b'\x16'+op(0x6f,ORE48_LIST[1])+op(0x6f,0x06002bdd),'Int32'),s14('ore_comma49'),s14('ore_epoch48')+op(0x28,0x06004ec0)))
 get14(a,'full_key_now56');get14(a,'full_key56');a.add(op(0x28,0x0a000085));a.jump(0x3a,skip)
 ore_snapshot53(a,top,grid,q+'_full56',True)
 ore_file49(a,'full_path56',join28(str28(now14(),'Int32'),s14('newline'),s14('ore_map49')+op(0x28,0x06004ec0),s14('ore_end49')));copy27(a,'full_key_now56','full_key56');a.jump(0x38,skip);a.mark(q+'_full56_release');a.mark(skip)
