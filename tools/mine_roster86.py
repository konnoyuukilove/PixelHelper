# Match native mine BindHeroList (type9): exclude34119.InBattleHeroIdList,
# refresh native31010 powers, then native one-key power/attack ordering.
# Keep ArenaData and all saved/main formations untouched.
POWER86=handler14('31011');ANIMALS86=handler14('35902')
ACK19[31011]='mine_power86';ACK19[35902]='mine_animals86';ACK19_RVAS.update([POWER86,ANIMALS86])
group47('mine_self',2,'mine_power86 mine_animals86')
QUIET27.update({'mine_power86':'mine_power_owner86','mine_animals86':'mine_animals_owner86'})
rv86=p.net.mdtables.MethodDef.rows[0x2837-1].Rva
MANUAL27[rv86]='mine_animals_owner86'
if not any(x[0]==rv86 for x in methods):methods.append((rv86,0,code(rv86),0))

def mine_prepare86(a):
 q='prepare86_'+str(len(a.code));num14(a,'mine_slots');a.add(i16(3));a.jump(0x3f,q+'_open')
 save14(a,'mine_team_ready78',b'\x16');stage19(a,6);save14(a,'mine_due27',b'\x16');save14(a,'mine_retry_at',now14()+i16(1)+b'\x58');serial_finish_family47(a,'mine_self');a.jump(0x38,'end')
 a.mark(q+'_open');manual_busy18(a,['AnimalWindow','FormationWindow','EmbattleWindow'], 'end')
 a.add(now14());num14(a,'mine_power_ready86');a.add(b'\x59'+i16(60));a.jump(0x3f,q+'_power_ok')
 _req_base43(a,'mine_power86',send14(0x060005a1),9);a.mark(q+'_power_ok')
 a.add(now14());num14(a,'mine_animals_ready86');a.add(b'\x59'+i16(600));a.jump(0x3f,q+'_animals_ok')
 _req_base43(a,'mine_animals86',send14(0x06002837),9);a.mark(q+'_animals_ok')

def mine_capture86(a):
 set14(a,'mine_blocked86','mine_comma86');base=b'\x04'+op(0x6f,0x06001308);refs=gl16(0x06001308)
 q='blocked86_'+str(len(a.code));a.add(base);a.jump(0x39,q+'_done');a.add(b'\x16\x0a');a.mark(q+'_loop')
 a.add(b'\x06'+base+op(0x6f,refs[0]));a.jump(0x3c,q+'_done')
 a.add(s14('mine_blocked86'));get14(a,'mine_blocked86');a.add(str28(base+b'\x06'+op(0x6f,refs[1]),'UInt32')+op(0x28,0x0a0001cf)+s14('mine_comma86')+op(0x28,0x0a0001cf)+op(0x28,0x06004ec1))
 a.add(b'\x06\x17\x58\x0a');a.jump(0x38,q+'_loop');a.mark(q+'_done')
 details28(a,'why_mine28',join28(s14('mine_refresh86'),s14('diag28_sep'),s14('mine_blocked86')+op(0x28,0x06004ec0)),True)

ALL86=inst16('HeroData')+op(0x7b,0x4003c9b)
HLIST86=0x1b000000+p.net.mdtables.MemberRef.rows[0x636-1].Class.row_index
def eligible86():
 a=IL();a.add(op(0x73,0x0a000636));a.add(ALL86);a.jump(0x39,'done');a.add(b'\x16\x0a');a.mark('loop')
 a.add(b'\x06'+ALL86+op(0x6f,MINE_HERO_REFS38[0]));a.jump(0x3c,'done')
 hero=ALL86+b'\x06'+op(0x6f,MINE_HERO_REFS38[1]);a.add(hero);a.jump(0x39,'next')
 # Comma boundaries avoid confusing hero1 and hero11.
 csv=s14('empty')+s14('mine_blocked86')+op(0x28,0x06004ec0)+op(0x28,0x0a0001cf)
 marker=join28(s14('mine_comma86'),str28(hero+op(0x6f,0x06000542),'UInt32'),s14('mine_comma86'))
 a.add(csv+marker+op(0x6f,CONTAINS16));a.jump(0x3a,'next');a.add(b'\x25'+hero+op(0x6f,0x0a000639))
 a.mark('next');a.add(b'\x06\x17\x58\x0a');a.jump(0x38,'loop');a.mark('done');return a.finish()
def cache86(n):return b'\x09'+i16(n)+b'\x9a'+op(0x74,HLIST86)
def sort86(base,fn):return base+op(0x7e,0x40051db)+b'\xfe\x06'+struct.pack('<I',fn)+op(0x73,0x0a00063b)+op(0x6f,0x0a00063c)
def mine_team38():
 a=IL();a.add(op(0x73,0x0a0005e1));a.add(MINE_SLOTS38);a.jump(0x39,'done')
 # Cache private eligible/selected lists once per request build, no per-slot repeated sorting.
 a.add(i16(2)+op(0x8d,0x0100000d)+b'\x0d')
 a.add(b'\x09\x16'+eligible86()+b'\xa2');a.add(sort86(cache86(0),0x60082d7))
 a.add(b'\x09\x17'+op(0x73,0x0a000636)+b'\xa2')
 for i in range(6):
  q='choose86_'+str(i);a.add(MINE_SLOTS38+op(0x6f,MINE_SLOT_REFS38[0])+i16(i));a.jump(0x3e,q)
  a.add(cache86(0)+op(0x6f,MINE_HERO_REFS38[0])+i16(i));a.jump(0x3e,q)
  a.add(cache86(1)+cache86(0)+i16(i)+op(0x6f,MINE_HERO_REFS38[1])+op(0x6f,0x0a000639));a.mark(q)
 a.add(sort86(cache86(1),0x60082d8))
 for i in range(6):
  q='team86_'+str(i);a.add(cache86(1)+op(0x6f,MINE_HERO_REFS38[0])+i16(i));a.jump(0x3e,q)
  slot=MINE_SLOTS38+i16(i)+op(0x6f,MINE_SLOT_REFS38[1]);a.add(slot);a.jump(0x39,q)
  hero=cache86(1)+i16(i)+op(0x6f,MINE_HERO_REFS38[1]);a.add(b'\x25'+op(0x73,0x060004bb))
  for val,setter in [(hero+op(0x6f,0x06000542),0x060004b0),(slot+op(0x6f,0x060004b1),0x060004b2),(hero+op(0x6f,0x06000544),0x060004b4),(hero+op(0x6f,0x0600055c),0x060004b6)]:a.add(b'\x25'+val+op(0x6f,setter))
  a.add(op(0x6f,0x0a0005e2));a.mark(q)
 a.mark('done');return a.finish()

_owned86=owned19
def owned19(rv,kind):
 c=_owned86(rv,kind)
 if rv not in [POWER86,ANIMALS86]:return c
 a=IL();eq14(a,'pending',ACK19[31011 if rv==POWER86 else 35902],'yes');a.jump(0x38,'done');a.mark('yes');save14(a,'reply_bg',b'\x17');a.mark('done');return c+a.finish()
_ack86=ack19
def ack19(rv,kind):return b'' if rv in [POWER86,ANIMALS86] else _ack86(rv,kind)
_quiet86=quiet_reply27
def quiet_reply27(rv):
 c=_quiet86(rv)
 if rv!=ANIMALS86:return c
 a=IL();num14(a,'mine_animals_owner86');a.jump(0x39,'done');a.add(now14());num14(a,'mine_animals_owner86');a.add(b'\x59'+i16(300));a.jump(0x3c,'done');save14(a,'reply_bg',b'\x17');a.mark('done');return c+a.finish()

def mine_post86(rv):
 a=IL()
 if rv in [POWER86,ANIMALS86]:
  kind,key=('mine_power86','mine_power_ready86') if rv==POWER86 else ('mine_animals86','mine_animals_ready86')
  save14(a,key,now14());eq14(a,'pending',kind,'owned');a.jump(0x38,'done');a.mark('owned');set14(a,'pending','empty');stage19(a,9);save14(a,'service_turn',i16(2));note14(a,'ready');a.mark('done')
 elif rv==handler14('37308'):
  # A manual success is also authoritative; never infer full from list length.
  li=b'\x04'+op(0x6f,0x06002fdf);a.add(li);a.jump(0x39,'done');count_mines28(a,37308)
  save14(a,'mine_team_ready78',b'\x16');save14(a,'mine_detail_ready',b'\x16');save14(a,'mine_due27',b'\x16');save14(a,'mine_retry_at',now14()+i16(1)+b'\x58')
  # Rate-limit the next fill attempt after a confirmed occupation, including manual ones.
  a.add(b'\x04'+op(0x6f,0x06002fdb)+b'\x17');a.jump(0x40,'pace_done')
  num14(a,'mine_slots');a.add(i16(3));a.jump(0x3c,'pace_done')
  save14(a,'mine_retry_at',now14()+i16(15)+b'\x58')
  a.mark('pace_done')
  num14(a,'extra_phase');a.add(i16(6));a.jump(0x3f,'phase_done');num14(a,'extra_phase');a.add(i16(10));a.jump(0x3d,'phase_done');stage19(a,6);a.mark('phase_done')
  for kind in ['mine_self','mine_friends','mine_detail','mine_team78','mine_snatch','mine_power86','mine_animals86']:
   eq14(a,'pending',kind,'cancel_'+kind);a.jump(0x38,'keep_'+kind);a.mark('cancel_'+kind);set14(a,'pending','empty');serial_finish_family47(a,'mine_self');a.mark('keep_'+kind)
  a.mark('done')
 return a.finish()
_post86=dispatch_after32
def dispatch_after32(rv):return _post86(rv)+mine_post86(rv)

_manual86=manual27
def manual27(rv):
 c=_manual86(rv)
 if rv!=rv86:return c
 a=IL();num14(a,'auto27');a.jump(0x3a,'done');eq14(a,'pending','mine_animals86','cancel');a.jump(0x38,'done')
 a.mark('cancel');set14(a,'pending','empty');serial_finish_family47(a,'mine_self');a.mark('done');return c+a.finish()
