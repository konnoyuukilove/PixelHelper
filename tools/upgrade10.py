from pathlib import Path
p=Path('egskip/tools/build_runtime.py');s=p.read_text()
s=s.replace('32768,65536]:','32768,65536,131072,131073]:')
s=s.replace("logs={}\n", """reserve_paths={}
for n in range(31):
 blob=('/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/reserve'+str(n)).encode('utf-16le')+b'\\0';reserve_paths[n]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
blob=b''.join([])
value='/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/reserve-updating';blob=value.encode('utf-16le')+b'\\0';reserve_updating=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
logs={}
""")
s=s.replace("('empty','')]:", "('empty',''),('operation_epoch','egskip_dispatch_operation_epoch_v10'),('operation_id','egskip_dispatch_operation_task_v10'),('operation_kind','egskip_dispatch_operation_kind_v10'),('opening','open'),('request','request')]:")
s=s.replace(" elif rva==0x18259c:"," elif rva==0xed9d0:a.add(b'\\x17') # attach an idle observer even when currently disabled\n elif rva in [0xef7db,0xef72f,0xeefbc]:\n  exists(a,4096);exists(a,131072);a.add(b'\\x60')\n elif rva==0x18259c:")
s=s.replace("a=IL();exists(a,4096);a.jump(0x39,'end')", "a=IL();exists(a,4096);a.jump(0x39,'end');reserve_for_refresh(a)")
s=s.replace(" a.add(op(0x72,extra_strings['dispatch_latch'])+op(0x28,0x06004ec0));dispatch_epoch(a,'check_');", " exists(a,131072);a.jump(0x3a,'skip_old_latch');a.add(op(0x72,extra_strings['dispatch_latch'])+op(0x28,0x06004ec0));dispatch_epoch(a,'check_');")
s=s.replace("a.add(op(0x28,0x0a000085));a.jump(0x3a,'end')\n a.add(b'\\x02'+op(0x7b,0x04004471))", "a.add(op(0x28,0x0a000085));a.jump(0x3a,'end');a.mark('skip_old_latch')\n a.add(b'\\x02'+op(0x7b,0x04004471))")
insert='''
# V10 shared operation state. Task ID matching prevents unrelated updates unlocking a request.
def get_stored(a,key):a.add(op(0x72,extra_strings[key])+op(0x28,0x06004ec0))
def set_stored(a,key,val):a.add(op(0x72,extra_strings[key])+op(0x72,extra_strings[val])+op(0x28,0x06004ec1))
def operation_epoch(a,prefix):
 exists(a,131073);a.jump(0x39,prefix+'alt');a.add(op(0x72,extra_strings['yes']));a.jump(0x38,prefix+'done');a.mark(prefix+'alt');a.add(op(0x72,extra_strings['alternate']));a.mark(prefix+'done')
def busy_operation(a):
 get_stored(a,'operation_epoch');operation_epoch(a,'busy_');a.add(op(0x28,0x0a000085));a.jump(0x3a,'end')
def remaining(a):a.add(op(0x28,0x0a000647)+op(0x7b,0x04003af2)+op(0x6f,0x060027fa))
def quota_guard(a):
 a.add(op(0x72,reserve_updating)+op(0x28,0x0a0000e1));a.jump(0x3a,'end')
 for n in range(31):
  a.add(op(0x72,reserve_paths[n])+op(0x28,0x0a0000e1));a.jump(0x39,'quota_next'+str(n));remaining(a);a.add(op(0x20,n));a.jump(0x43,'end');a.jump(0x38,'quota_done');a.mark('quota_next'+str(n))
 remaining(a);a.add(b'\\x19');a.jump(0x43,'end');a.mark('quota_done')
def id_string(a,idcode):a.add(idcode+op(0x8c,0x01000183)+op(0x6f,0x0a0000ec))
def mark_operation(a,idcode,kind):
 a.add(op(0x72,extra_strings['operation_id']));id_string(a,idcode);a.add(op(0x28,0x06004ec1));set_stored(a,'operation_kind',kind)
 a.add(op(0x72,extra_strings['operation_epoch']));operation_epoch(a,'mark_');a.add(op(0x28,0x06004ec1))
def acknowledge(idcode,nullable=False,opening=False):
 a=IL()
 if nullable:a.add(b'\\x03');a.jump(0x39,'end')
 if opening:
  get_stored(a,'operation_kind');a.add(op(0x72,extra_strings['opening'])+op(0x28,0x0a000085));a.jump(0x39,'end')
 get_stored(a,'operation_id');id_string(a,idcode);a.add(op(0x28,0x0a000085));a.jump(0x39,'end');set_stored(a,'operation_epoch','empty');set_stored(a,'operation_kind','empty');a.mark('end');return a.finish()
def reserve_for_refresh(a):
 exists(a,131072);a.jump(0x39,'reserve_refresh_done')
 a.add(op(0x28,0x0a000647)+op(0x7b,0x04003af2));a.jump(0x39,'end');quota_guard(a);busy_operation(a);a.mark('reserve_refresh_done')
def task_id():return b'\\x09'+op(0x6f,0x060027e7)
def auto_operations():
 a=IL();exists(a,131072);a.jump(0x39,'end');top_is_self(a)
 a.add(op(0x28,0x0a000647)+op(0x7b,0x04003af2));a.jump(0x39,'end');quota_guard(a);busy_operation(a)
 a.add(b'\\x02'+op(0x7b,0x04004471));a.jump(0x3a,'end')
 a.add(op(0x28,0x0a000647)+op(0x7b,0x04003af2)+op(0x6f,0x060027fe)+b'\\x0a\\x06');a.jump(0x39,'end')
 # Three passes: completed first, then running (only above 10), then unassigned scrolls.
 a.add(b'\\x18\\x0b');a.mark('pass');a.add(b'\\x07\\x17');a.jump(0x40,'enumerate');remaining(a);a.add(b'\\x1f\\x0a');a.jump(0x43,'pass_end')
 a.mark('enumerate');a.add(b'\\x06'+op(0x6f,0x0a000648)+b'\\x0c');a.jump(0x38,'next')
 a.mark('task');a.add(b'\\x12\\x02'+op(0x28,0x0a000649)+b'\\x0d\\x09');a.jump(0x39,'next')
 a.add(b'\\x09'+op(0x6f,0x060027eb)+b'\\x07');a.jump(0x40,'next');dispatch_config(a);a.jump(0x39,'next');dispatch_config(a);a.add(op(0x7b,0x040002df));a.jump(0x39,'next');dispatch_config(a);a.add(op(0x7b,0x040002df)+b'\\x8e\\x69\\x16');a.jump(0x3e,'next')
 dispatch_config(a);a.add(op(0x7b,0x040002df)+b'\\x16\\x94\\x20'+struct.pack('<i',40011));a.jump(0x3b,'selected')
 a.mark('next');a.add(b'\\x12\\x02'+op(0x28,0x0a00064a));a.jump(0x3a,'task')
 a.add(b'\\x12\\x02\\xfe\\x16'+struct.pack('<I',0x1b0005aa)+op(0x6f,0x0a000019));a.mark('pass_end');a.add(b'\\x07\\x17\\x59\\x0b\\x07\\x16');a.jump(0x3c,'pass');a.jump(0x38,'end')
 a.mark('selected');a.add(b'\\x12\\x02\\xfe\\x16'+struct.pack('<I',0x1b0005aa)+op(0x6f,0x0a000019)+b'\\x07\\x18');a.jump(0x40,'open')
 mark_operation(a,task_id(),'request');a.add(op(0x28,0x0a000480)+task_id()+op(0x6f,0x06004fa6));a.jump(0x38,'end')
 a.mark('open');mark_operation(a,task_id(),'opening');a.add(op(0x28,0x0a000480)+b'\\x09'+op(0x6f,0x06004fb1));a.mark('end');return a.finish()
def team_id():return b'\\x02'+op(0x7b,0x04004467)+op(0x6f,0x060027e7)
def team_operation():
 a=IL();exists(a,131072);a.jump(0x39,'end');top_is_self(a)
 for f in [0x04004467,0x04004468]:a.add(b'\\x02'+op(0x7b,f));a.jump(0x39,'end')
 a.add(op(0x28,0x0a000647)+op(0x7b,0x04003af2));a.jump(0x39,'end');quota_guard(a);busy_operation(a)
 a.add(b'\\x02'+op(0x7b,0x04004468)+op(0x7b,0x040002df));a.jump(0x39,'end')
 a.add(b'\\x02'+op(0x7b,0x04004468)+op(0x7b,0x040002df)+b'\\x8e\\x69\\x16');a.jump(0x3e,'end')
 a.add(b'\\x02'+op(0x7b,0x04004468)+op(0x7b,0x040002df)+b'\\x16\\x94\\x20'+struct.pack('<i',40011));a.jump(0x40,'end')
 a.add(b'\\x02'+op(0x7b,0x04004467)+op(0x6f,0x060027eb));a.jump(0x39,'select')
 a.add(b'\\x02'+op(0x7b,0x04004467)+op(0x6f,0x060027eb)+b'\\x17');a.jump(0x40,'end');remaining(a);a.add(b'\\x1f\\x0a');a.jump(0x43,'end')
 a.add(b'\\x02'+op(0x7b,0x04004467)+op(0x6f,0x060027ed)+b'\\x16');a.jump(0x3e,'end')
 dispatch_base(a);a.jump(0x39,'end');dispatch_base(a);a.add(op(0x7b,0x040002e8)+b'\\x16');a.jump(0x3e,'end')
 item_count(a,1001)
 # Exactly the native displayed price: ceiling(leftSec / interval + baseValue).
 a.add(b'\\x02'+op(0x7b,0x04004467)+op(0x6f,0x060027ed)+b'\\x76\\x6b');dispatch_base(a);a.add(op(0x7b,0x040002e8)+b'\\x6b\\x5b');dispatch_base(a);a.add(op(0x7b,0x040002e9)+b'\\x6b\\x58\\x6c'+op(0x28,0x0a0006d8)+b'\\x69\\x6a');a.jump(0x3f,'end')
 mark_operation(a,team_id(),'request');a.add(b'\\x02\\x14\\x14'+op(0x28,0x06006d8e)+b'\\x2a')
 a.mark('select')
 for count in [False,True]:
  a.add(op(0x28,0x0a000480)+b'\\x02'+op(0x7b,0x04004468)+op(0x6f,0x06004fa9))
  if count:a.add(op(0x6f,0x0a00063d)+b'\\x16');a.jump(0x3e,'end')
  else:a.jump(0x39,'end')
 a.add(b'\\x02\\x14\\x14'+op(0x28,0x06006d8c)+b'\\x02'+op(0x28,0x06006d83));a.jump(0x39,'end')
 mark_operation(a,team_id(),'request');a.add(b'\\x02\\x14\\x14'+op(0x28,0x06006d8d)+b'\\x2a');a.mark('end')
 return a.finish()
def team_timer_before():
 a=IL();a.add(team_operation()+b'\\x02'+op(0x7b,0x04004467));a.jump(0x39,'stop')
 a.add(b'\\x02'+op(0x7b,0x04004467)+op(0x6f,0x060027eb)+b'\\x17');a.jump(0x3b,'end');a.mark('stop');a.add(b'\\x2a');a.mark('end');return a.finish()
# Always attach the 1-second native observer to allow live toggling on an unstarted task.
c=patched(0xed9d0,[(0x295,0x2a3,b'')]);assert c[-1]==0x2a
methods.append((0xed9d0,131072,c[:-1]+acknowledge(team_id(),opening=True)+b'\\x2a',0))
methods.append((0xee9e8,131072,code(0xee9e8),0))
for rva in [0x73f6c,0x73fec,0x44d31]:methods.append((rva,131072,code(rva),0))
'''
s=s.replace('\nfor rva,bit,changed,extra_shift in methods:',insert+'\nfor rva,bit,changed,extra_shift in methods:')
s=s.replace("if rva==0xef7db:changed=code(rva)[:-1]+auto_dispatch()+b'\\x2a'", "if rva==0xef7db:changed=code(rva)[:-1]+auto_operations()+auto_dispatch()+b'\\x2a'")
s=s.replace("before+=auto_dispatch() if rva==0xef7e4 else b''", "before+=(auto_operations()+auto_dispatch()) if rva==0xef7e4 else b''\n if rva==0xee9e8:before+=team_timer_before()\n if rva==0x73f6c:before+=acknowledge(b'\\x03'+op(0x6f,0x060027e7),nullable=True)\n if rva==0x73fec:before+=acknowledge(b'\\x03')\n if rva==0x44d31:\n  a=IL();exists(a,131072);a.jump(0x39,'end');mark_operation(a,b'\\x03','request');a.mark('end');before+=a.finish()")
s=s.replace("'runtime_manifest_v08.json']", "'runtime_manifest_v08.json','runtime_manifest_v09.json']")
p.write_text(s)
