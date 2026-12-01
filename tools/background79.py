# 30406 is a presentation-only async-void launcher. Its independent push is
# not the challenge ACK: suppress it BEFORE creating an async state machine.
# 30401/30402/31403 feed the same shared presentation model. Owned background
# pushes must not overwrite a manually displayed battle's model either.
COMBAT79={'god_fight':(14,'combat_god79',0x06003403),
          'world_fight':(20,'combat_world79',0x06001140),
          'mine_snatch':(9,'combat_mine79',0x06002fd8)}
COMBAT79_MANUAL={p.net.mdtables.MethodDef.rows[(ctor&0xffffff)-1].Rva:key for _,key,ctor in COMBAT79.values()}
# Manual rival-team navigation happens before the mine request ctor.
COMBAT79_MANUAL[0x3ee28]='combat_mine79'
for rv,key in COMBAT79_MANUAL.items():
 if rv not in MANUAL27:MANUAL27[rv]=key
 if not any(x[0]==rv for x in methods):methods.append((rv,0,code(rv),0))
_combat_quiet79=quiet_action27
def quiet_action27(kind,action):
 if kind in COMBAT79:
  a=IL();save14(a,COMBAT79[kind][1],now14());save14(a,'auto27',b'\x17');a.add(action);save14(a,'auto27',b'\x16');action=a.finish()
 return _combat_quiet79(kind,action)
_combat_manual79=manual27
def manual27(rv):
 prefix=_combat_manual79(rv)
 if rv not in COMBAT79_MANUAL:return prefix
 a=IL();num14(a,'auto27');a.jump(0x3a,'done79');save14(a,COMBAT79_MANUAL[rv],b'\x16');a.mark('done79');return prefix+a.finish()
COMBAT79_PUSH={handler14(str(n)):getter for n,getter in [(30401,0x060004c7),(30402,0x060004d8),(31403,0x060004e8),(30406,0x060004f8)]}
def background79(rv):
 if rv not in COMBAT79_PUSH:return b''
 a=IL()
 # Lease belongs to a sent challenge, survives ACK ordering and turning daily
 # OFF while a response is in flight; a manual ctor releases its own lease.
 for typ,key,_ in COMBAT79.values():
  q='native79_'+str(typ)
  a.add(b'\x04'+op(0x6f,COMBAT79_PUSH[rv])+i16(typ));a.jump(0x40,q)
  num14(a,key);a.jump(0x39,'native79')
  a.add(now14());num14(a,key);a.add(b'\x59');a.add(i16(0));a.jump(0x3f,'native79')
  a.add(now14());num14(a,key);a.add(b'\x59'+i16(300));a.jump(0x3c,'native79')
  a.add(b'\x2a');a.mark(q)
 a.mark('native79');return a.finish()
for rv in COMBAT79_PUSH:
 assert not any(x[0]==rv for x in methods)
 methods.append((rv,0,code(rv),0))
