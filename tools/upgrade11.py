from pathlib import Path
p=Path('egskip/tools/build_runtime.py');s=p.read_text()
s=s.replace('256,512,1024,2048,','256,512,513,1024,1025,2048,')
s=s.replace("('request','request')]:", "('request','request'),('box_pending','egskip_box_pending_v11'),('summon_pending','egskip_summon_pending_v11')]:")
s=s.replace("a=IL();exists(a,512);a.jump(0x39,'end');due(a,2);top_is_self(a)", "a=IL();exists(a,512);a.jump(0x39,'end');a.add(op(0x28,0x06004edd)+b'\\x02'+op(0x7b,0x040041cd)+op(0x28,0x0a000051));a.jump(0x39,'end');inventory_busy(a,'box_pending',513)")
s=s.replace("log(a,'AUTO_BOX');a.add(b'\\x02\\x14\\x14'+op(0x28,0x0600651f))", "log(a,'AUTO_BOX');a.add(b'\\x02'+op(0x28,0x060064fa))")
s=s.replace("a=IL();exists(a,1024);a.jump(0x39,'end');due(a,2);top_is_self(a)", "a=IL();exists(a,1024);a.jump(0x39,'end');top_is_self(a);inventory_busy(a,'summon_pending',1025);a.add(op(0x28,0x0a0000b6)+op(0x7b,0x04003aa6));a.jump(0x39,'end')")
# The native PlayAction overwrites its own track speed; change that argument too.
s=s.replace("[(0x2b,0x30,b'\\x22'+struct.pack('<f',1000.0/60.0))]", "[(0x2b,0x30,b'\\x22'+struct.pack('<f',1.0)),(0x77,0x7c,b'\\x22'+struct.pack('<f',1000.0))]")
s=s.replace("(0x6c,0x83,b'\\x17')]),0))", "(0x6c,0x83,b'\\x17'),(0x8c,0x91,b'\\x17')]),0))")
# Replace only arena result presentation, preserving native OnDispose score/rank refresh.
a=s.index('for arena_rva in [0x11d89c,0x13a310]:');b=s.index('# Multi-team arena:',a)
s=s[:a]+"for arena_rva in [0x11d89c,0x13a310]:\n essential=b'\\x02'+op(0x28,0x0a000499)+op(0x7d,0x040045db) if arena_rva==0x11d89c else b''\n methods.append((arena_rva,16384,essential+close_later()+b'\\x2a',0))\n"+s[b:]
# Arena-only completion variant; ordinary and main modes retain the original await flow.
s=s.replace(' if rva==0xccddf:', " if rva==0x17cfc0:\n  exists(a,16384);a.jump(0x39,'no');a.add(b'\\x02'+op(0x7b,0x04004d2b)+op(0x7b,0x04004060));a.jump(0x39,'normal_arena');a.add(b'\\x02'+op(0x7b,0x04004d2b)+op(0x7b,0x04004060)+b'\\x18');a.jump(0x40,'no')\n  a.add(op(0x28,0x0a000961)+op(0x7b,0x04003d74)+b'\\x1f\\x0d');a.jump(0x3b,'yes');a.add(op(0x28,0x0a000961)+op(0x7b,0x04003d74)+b'\\x1f\\x34');a.jump(0x40,'no');a.jump(0x38,'yes')\n  a.mark('normal_arena');a.add(op(0x28,0x0a0004bf)+op(0x6f,0x06005c93)+b'\\x1c');a.jump(0x40,'no');a.mark('yes');a.add(b'\\x17');a.jump(0x38,'test');a.mark('no');a.add(b'\\x16')\n elif rva==0xccddf:")
insert='''
# V11: single in-flight operation per owned-inventory feature. Rearming uses a root epoch flag.
def inventory_epoch(a,bit,prefix):
 exists(a,bit);a.jump(0x39,prefix+'alt');a.add(op(0x72,extra_strings['yes']));a.jump(0x38,prefix+'done');a.mark(prefix+'alt');a.add(op(0x72,extra_strings['alternate']));a.mark(prefix+'done')
def inventory_busy(a,key,bit):
 get_stored(a,key);inventory_epoch(a,bit,'inventory_busy_');a.add(op(0x28,0x0a000085));a.jump(0x3a,'end')
def inventory_start(key,bit,flag):
 a=IL();exists(a,flag);a.jump(0x39,'end');a.add(op(0x72,extra_strings[key]));inventory_epoch(a,bit,'start_');a.add(op(0x28,0x06004ec1));a.mark('end');return a.finish()
def schedule(a,target,method):
 a.add(b'\\x17\\x6a'+target+b'\\xfe\\x06'+struct.pack('<I',method)+op(0x73,0x0a0000ab)+op(0x28,0x06004eee)+b'\\x26')
def box_ready():
 a=IL();exists(a,512);a.jump(0x39,'end');set_stored(a,'box_pending','empty');schedule(a,b'\\x02',0x060064f4);a.mark('end');return a.finish()
def summon_ready():
 a=IL();exists(a,1024);a.jump(0x39,'end');a.add(b'\\x02'+op(0x7b,0x04004765)+op(0x7b,0x04003ce8)+b'\\x18');a.jump(0x40,'end')
 # Get the still-open caller; do not reopen a summon page the user left.
 target=b'\\x14'+op(0x28,0x2b000348)
 a.add(target+b'\\x14'+op(0x28,0x0a000051));a.jump(0x3a,'end');set_stored(a,'summon_pending','empty')
 a.add(op(0x28,0x0a0000b6)+b'\\x17'+op(0x7d,0x04003aa6));schedule(a,target,0x06007717);a.mark('end');return a.finish()
for rva,flag in [(0x90f88,512),(0x93627,512),(0x14c120,1024),(0x14b052,1024),(0x14c5b1,1024)]:methods.append((rva,flag,b'',0))
methods.append((0x17cfc0,16384,patched(0x17cfc0,[(0x17e,0x279,br(0x38,0x17e,0x279))]),0))
'''
s=s.replace('\nfor rva,bit,changed,extra_shift in methods:',insert+'\nfor rva,bit,changed,extra_shift in methods:')
s=s.replace(' if rva==0x18efe0:changed=tower_win_changed()', " if rva==0x90f88:changed=code(rva)[:-1]+auto_box()+b'\\x2a'\n if rva==0x93627:changed=code(rva)[:-1]+box_ready()+b'\\x2a'\n if rva==0x14c120:changed=code(rva)[:-1]+auto_summon()+b'\\x2a'\n if rva==0x14b052:changed=code(rva)[:-1]+summon_ready()+b'\\x2a'\n if rva==0x14c5b1:changed=code(rva)\n if rva==0x18efe0:changed=tower_win_changed()")
s=s.replace(" before+=auto_dispatch()", " before+=auto_dispatch()")
needle=" if rva==0xee9e8:before+=team_timer_before()"
s=s.replace(needle, " if rva==0x91b88:before+=inventory_start('box_pending',513,512)\n if rva==0x14c5b1:before+=inventory_start('summon_pending',1025,1024)\n if rva==0x14c120:\n  a=IL();a.add(b'\\x02\\x14'+op(0x28,0x0a000051));a.jump(0x39,'end');a.add(b'\\x2a');a.mark('end');before+=a.finish()\n"+needle)
s=s.replace("'runtime_manifest_v09.json']", "'runtime_manifest_v09.json','runtime_manifest_v10.json']")
p.write_text(s)
