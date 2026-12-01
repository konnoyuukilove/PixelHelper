# Additional free resource claims use the same type-2 route as native ad-free exchange.
ADS26_ALTS={handler14('36902'):'mine_ad_data26',handler14('36904'):'mine_ad_claim26',handler14('31611'):'tower_ad_claim26'}
def observe_ads26(rv):
 if rv!=handler14('36902'):return b''
 a=IL();save14(a,'mine_ad_ready26',b'\x16');save14(a,'access_ready',b'\x16')
 for kind,key,target in [('access_data','access_ready',i16(40066)),('mine_ad_data26','mine_ad_ready26',read17('mine_ad_item26'))]:
  q='way29_'+kind;eq14(a,'pending',kind,q);a.jump(0x38,q+'_end');a.mark(q)
  route_match29(a,target,q+'_end',q+'_ok');a.mark(q+'_ok');save14(a,key,now14())
  if kind=='mine_ad_data26':a.add(s14('mine_ad_seen26'));get14(a,'mine_ad_item26');a.add(op(0x28,0x06004ec1))
  a.mark(q+'_end')
 return a.finish()
def ack_ads26(rv):
 if rv not in ADS26_ALTS:return b''
 kind=ADS26_ALTS[rv];a=IL();exists(a,262144);a.jump(0x39,'done');eq14(a,'pending',kind,'match');a.jump(0x38,'done');a.mark('match')
 if kind=='mine_ad_data26':num14(a,'mine_ad_ready26');a.jump(0x39,'done')
 elif kind=='mine_ad_claim26':
  info=b'\x04'+op(0x6f,0x06002e13);a.add(info);a.jump(0x39,'done');a.add(info+op(0x6f,0x06002df0)+b'\x18');a.jump(0x40,'done');save14(a,'mine_ad_ready26',b'\x16');a.add(info+op(0x6f,0x06002df2));num14(a,'mine_ad_buy26');a.jump(0x3d,'claim_progress26');num14(a,'mine_ad_item26');a.add(i16(1026));a.jump(0x40,'claim_cave26');save14(a,'mine_ad_due26_20',now14()+i16(60)+b'\x58');a.jump(0x38,'claim_progress26');a.mark('claim_cave26');save14(a,'mine_ad_due26_22',now14()+i16(60)+b'\x58');a.mark('claim_progress26')
 else:
  a.add(b'\x04'+op(0x6f,0x06000958));num14(a,'expect_id');a.jump(0x40,'done');save14(a,'tower_ready26',b'\x16')
 set14(a,'pending','empty');note14(a,'ready');a.mark('done');return a.finish()
def mine_ads26(a):
 for phase,item,nextphase in [(20,1026,22),(22,1039,0)]:
  suffix=str(phase);due='mine_ad_due26_'+suffix
  a.mark('adv'+suffix);skip30(a,'mine_tools' if phase==20 else 'mine_energy',(nextphase,'adventure_phase'),done='adv_done');manual_busy18(a,['CommonObtainWayWindow','ResNotEnoughWindow'],'adv_done');a.add(now14());num14(a,due);a.jump(0x3f,'mine_ad_next26_'+suffix)
  save14(a,'mine_ad_ready26',b'\x16');save14(a,'mine_ad_item26',i16(item));request18(a,'mine_ad_data26',msg16(0x06002ded,(0x06002dec,i16(item))),phase+1,i16(item))
  a.mark('adv'+str(phase+1));skip30(a,'mine_tools' if phase==20 else 'mine_energy',(nextphase,'adventure_phase'),done='adv_done');manual_busy18(a,['CommonObtainWayWindow','ResNotEnoughWindow'],'adv_done');fresh17(a,'mine_ad_ready26',15,'mine_ad_finish26_'+suffix);num14(a,'mine_ad_seen26');a.add(i16(item));a.jump(0x40,'mine_ad_finish26_'+suffix)
  a.add(op(0x28,0x0a0004bb)+op(0x6f,0x060051a1));a.jump(0x39,'mine_ad_finish26_'+suffix);a.add(ACCESS19);a.jump(0x39,'mine_ad_finish26_'+suffix);a.add(ACCESS19+op(0x6f,0x06002df8));a.jump(0x3a,'mine_ad_finish26_'+suffix);a.add(ACCESS19+op(0x6f,0x06002df2)+ACCESS19+op(0x6f,0x06002df4));a.jump(0x41,'mine_ad_finish26_'+suffix)
  save14(a,'mine_ad_buy26',ACCESS19+op(0x6f,0x06002df2));request18(a,'mine_ad_claim26',msg16(0x06002e12,(0x06002e0f,i16(item)),(0x06002e11,b'\x18')),phase,i16(item))
  a.mark('mine_ad_finish26_'+suffix);mine_ad_end30(a,phase);save14(a,due,now14()+i16(60)+b'\x58');a.mark('mine_ad_next26_'+suffix);
  if nextphase==0:save14(a,'adventure_at',now14()+i16(300)+b'\x58')
  advance18(a,nextphase);a.jump(0x38,'adv_done')

def tower_query26():
 a=IL();save14(a,'tower_owner26',b'\x17');a.add(send14(0x06000f2d));return a.finish()
def tower_manual26():
 a=IL();save14(a,'tower_owner26',b'\x16');return a.finish()
def tower_ui26():
 a=IL();save14(a,'reply_bg',b'\x16');num14(a,'tower_owner26');a.jump(0x39,'done');save14(a,'reply_bg',b'\x17');a.mark('done');return a.finish()
assert not any(x[0]==0x45400 for x in methods)
methods.append((0x45400,0,code(0x45400),0))

def afk_timeout26(a):
 eq14(a,'pending','afk','afk_wait26');eq14(a,'pending','afk_data','afk_wait26');a.jump(0x38,'afk_timeout_done26');a.mark('afk_wait26');save14(a,'afk_retry26',now14());save14(a,'afk_need26',b'\x17');a.mark('afk_timeout_done26')
