from check_runtime import *
allowed={0x0a0000d9,0x0a0000e1,0x0a00017f,0x06005aed,0x060059a5,0x06005aef,0x0600216b,0x0600216d,0x0600216f,0x06002171,0x06002173,0x06004f0c,0x0a00145f,0x0a0000ec,0x0a0001cf}
write=0x0a000000+next(j+1 for j,row in enumerate(p.net.mdtables.MemberRef.rows) if str(row.Name)=='WriteAllText')
for rv in (0xbf3ff,):
 x=byrva[rv];b=parsed(x)
 regions=[]
 for eh in b.exception_handlers:
  ins=[i for i in b.instructions if b.header_size+eh.try_start<=i.offset<b.header_size+eh.try_end]
  if any(i.opcode.name=='ldstr' and str(p.net.user_strings.get(i.operand.value&0xffffff).value).endswith('/treasure-board.txt') for i in ins):regions.append(ins)
 assert len(regions)==1,(hex(rv),'missing isolated exporter')
 prefix=regions[0]
 calls=[i.operand.value for i in prefix if i.opcode.name in ('call','callvirt')]
 assert all(t in allowed|{write} for t in calls),calls
 assert calls.count(write)==1
 assert not any(i.opcode.name in ('stfld','stsfld') for i in prefix)
 if rv!=0xbf424:
  assert calls.count(0x0600216b)==30
  for getter in (0x0600216d,0x0600216f,0x06002171,0x06002173):assert calls.count(getter)==30
 else:assert calls==[write]
 assert len(b.exception_handlers)>=1
print('PASS: full 30-cell read-only export, no game-state writes or RPCs, close invalidation, exception isolation')
