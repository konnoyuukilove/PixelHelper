# v17: a fair background worker, independent of long pass/activity sweeps.
F17=inst16('FarmData');FC17=inst16('FarmController');CAT17=inst16('CatSpriteData');CC17=inst16('CatSpriteController');G17=inst16('GuildData')
LF17=fl16(0x4003b59);LSEED17=gl16(0x06004fe6);LSHOP17=gl16(0x06005f34)
ACK17={38402:'farm_data',38404:'farm_change',39002:'cat_data',39005:'cat_reward',36402:'town_data',36404:'town_buy'}
OBS17={34231,34233,34235,34258,34260,38402,38404,39002,39005,36402,36404}
def read17(key):
 a=IL();num14(a,key);return a.finish()
def stage17(a,n):save14(a,'worker_phase',i16(n))
def request17(a,kind,action,nextphase):
 serial_guard47(a,kind)
 stage17(a,nextphase);
 if kind=='farm_change':inc14(a,'farm_batch')
 save14(a,'recover',b'\x16');request14(a,kind,action)
def done17(a,n):stage17(a,n);a.jump(0x38,'worker_done')
def fresh17(a,key,maxage,skip):
 num14(a,key);a.jump(0x39,skip);a.add(now14());num14(a,key);a.add(b'\x59'+i16(maxage));a.jump(0x3c,skip)
def observe17(opcode):
 # Cache the exact real response, even when the user opened the window before enabling.
 a=IL()
 if opcode in [34231,34233,34235]:
  gid={34231:0x06001625,34233:0x06001643,34235:0x06001653}[opcode]
  if opcode!=34231:a.add(b'\x04'+op(0x6f,gid));num14(a,'known_sea');a.jump(0x40,'end')
  save14(a,'known_sea',b'\x04'+op(0x6f,gid))
  for key,getter in ({'sea_left':0x06001629,'sea_box_count':0x0600162d,'sea_box_max':0x0600162f}.items() if opcode==34231 else {'sea_left':0x06001647,'sea_box_count':0x06001649}.items() if opcode==34233 else {'sea_box_count':0x06001657}.items()):save14(a,key,b'\x04'+op(0x6f,getter)+b'\x69')
  if opcode==34231:save14(a,'sea_until',now14()+b'\x04'+op(0x6f,0x06001631)+b'\x69\x58')
  save14(a,'sea_ready',b'\x17')
 elif opcode in [34258,34260]:save14(a,'chain_ready',b'\x17')
 elif opcode==38402:save14(a,'farm_ready',now14())
 elif opcode==38404:
  # Requery before the next fertilizer: change replies may contain only a subset.
  save14(a,'farm_ready',b'\x16')
 elif opcode==39002:save14(a,'cat_ready',now14())
 elif opcode==39005:save14(a,'cat_ready',b'\x16')
 elif opcode==36402:save14(a,'town_ready',now14());save14(a,'town_type',b'\x04'+op(0x6f,0x06002a20))
 a.mark('end');return a.finish()
def ack17(kind):
 a=IL();exists(a,262144);a.jump(0x39,'end');eq14(a,'pending',kind,'matched');a.jump(0x38,'end');a.mark('matched')
 if kind in ['town_data','town_buy']:
  a.add(b'\x04'+op(0x6f,0x06002a20 if kind=='town_data' else 0x06002a32));num14(a,'town_expect');a.jump(0x40,'end')
  if kind=='town_buy':a.add(b'\x04'+op(0x6f,0x06002a34));num14(a,'town_buy_id');a.jump(0x40,'end')
 a.mark('clear');
 if kind=='town_buy':
  stage17(a,4);num14(a,'town_expect');a.add(i16(4));a.jump(0x3b,'town_requery30');stage17(a,6);a.mark('town_requery30');save14(a,'town_ready',b'\x16')
 if kind in {'farm_data','farm_change','farm_pick','farm_harvest','cat_data','cat_reward','town_data','town_buy'}:save14(a,'service_turn',b'\x17')
 set14(a,'pending','empty');note14(a,'ready');a.mark('end');return a.finish()
def events17(a):
 # These checks do not wait behind passes; a zero-draw sea can still have a chest.
 num14(a,'sea_ready');a.jump(0x39,'fast_chain');num14(a,'sea_until');a.add(now14());a.jump(0x43,'fast_chain');num14(a,'known_sea');a.jump(0x39,'fast_chain')
 num14(a,'sea_box_max');a.jump(0x39,'fast_sea_draw');num14(a,'sea_box_count');num14(a,'sea_box_max');a.jump(0x3f,'fast_sea_draw');save14(a,'sea_ready',b'\x16');req16(a,'sea_box',msg16(0x06001652,(0x06001651,read17('known_sea'))),0,read17('known_sea'))
 a.mark('fast_sea_draw');num14(a,'sea_left');a.jump(0x39,'fast_chain');save14(a,'sea_ready',b'\x16');req16(a,'sea',msg16(0x06001642,(0x06001641,read17('known_sea'))),0,read17('known_sea'))
 a.mark('fast_chain');num14(a,'chain_ready');a.jump(0x39,'fast_events_done');a.add(H16+op(0x7b,0x4003a68));a.jump(0x39,'fast_events_done');a.add(H16+op(0x7b,0x4003a69)+b'\x16'+op(0x28,0x06004f0b));a.jump(0x43,'fast_events_done')
 module=loop16(a,H16+op(0x7b,0x4003a6a),LM16,'fast_mod','fast_events_done');a.add(module);a.jump(0x39,'fast_mod_next');a.add(module+op(0x6f,0x06001776)+b'\x16'+op(0x28,0x06004f0b));a.jump(0x43,'fast_mod_next');pack=HC16+module+op(0x6f,0x0600178c)+op(0x6f,0x06004f7b);a.add(pack);a.jump(0x39,'fast_mod_next');a.add(pack+op(0x6f,0x0600176b)+op(0x28,0x0a000290));a.jump(0x39,'fast_mod_next');a.add(pack+op(0x6f,0x0600176d)+b'\x18');a.jump(0x3b,'fast_mod_next')
 save14(a,'chain_ready',b'\x16');pid=pack+op(0x6f,0x06001769);mid=module+op(0x6f,0x06001774);req16(a,'chain',msg16(0x060017a2,(0x0600179d,H16+op(0x7b,0x4003a68)),(0x0600179f,pid),(0x060017a1,mid)),0,pid,mid);a.mark('fast_mod_next');next16(a,'fast_mod');a.mark('fast_events_done')
# Persist the last expected acceleration per role/crop/plot, not a lifetime
# one-dose cap. Only a fresh, sufficiently reduced deadline permits another.
def fert_key66(fid):return pref_path30(join28(s14('fert_prefix66'),str28(fid)))
def fert_expected73(fid):return pref_path30(join28(s14('fert_expected_prefix73'),str28(fid)))
def fert_reset66(a,fid):
 for key in [fert_key66(fid),fert_expected73(fid)]:a.add(key+s14('empty')+op(0x28,0x0a00020a)+op(0x28,PREF_SAVE30))
def fert_signature66(it):return join28(getter28(it,0x06003521),s14('diag28_sep'),getter28(it,0x06003525))
def fert_once66(a,it,fid,skip,duration):
 q='fert_progress73_'+str(len(a.code))
 a.add(fert_key66(fid)+s14('empty')+op(0x28,PREF_GET30)+fert_signature66(it)+op(0x28,0x0a000085));a.jump(0x39,q+'_allow')
 ore_text49(a,'fert_previous73',fert_expected73(fid)+s14('empty')+op(0x28,PREF_GET30))
 get14(a,'fert_previous73');a.add(op(0x28,0x0a000290));a.jump(0x3a,q+'_allow') # Migrate an old one-dose marker.
 # Natural elapsed time preserves the same deadline; it cannot authorize a
 # second dose. Require the last full acceleration, allowing 5s rounding.
 a.add(now14()+read17('growth_left')+b'\x58');get14(a,'fert_previous73');a.add(op(0x28,0x0a00017f)+i16(5)+b'\x58');a.jump(0x3e,q+'_allow')
 details28(a,'why_farm46',s14('fert_repeat66'),True);a.jump(0x38,skip);a.mark(q+'_allow')
 a.add(fert_key66(fid)+fert_signature66(it)+op(0x28,0x0a00020a)+op(0x28,PREF_SAVE30))
 a.add(fert_expected73(fid)+str28(now14()+read17('growth_left')+b'\x58'+i16(duration)+b'\x59','Int32')+op(0x28,0x0a00020a)+op(0x28,PREF_SAVE30))

def worker17(a):
 # One slot every 3 seconds leaves the original daily queue live between slots.
 save14(a,'worker_at',now14());serial_allowed47(a,'activity_list','events_skipped47');events17(a);a.mark('events_skipped47')
 for n in range(8):num14(a,'worker_phase');a.add(i16(n));a.jump(0x3b,'work'+str(n))
 done17(a,0)
 a.mark('work0');manual_busy18(a,['FarmCropWindow','FarmFertilizerWindow'],'worker_done');num14(a,'farm_batch');a.add(i16(36));a.jump(0x3f,'farm_batch_ok');save14(a,'farm_batch',b'\x16');done17(a,2);a.mark('farm_batch_ok');save14(a,'farm_ready',b'\x16');request17(a,'farm_data',send14(0x06003502),1)
 a.mark('work1');manual_busy18(a,['FarmCropWindow','FarmFertilizerWindow'],'worker_done');fresh17(a,'farm_ready',12,'farm_stale46');farm=F17+op(0x7b,0x4003b63);a.add(farm);a.jump(0x39,'farm_finish');a.add(farm+op(0x6f,0x06005de6));a.jump(0x39,'farm_finish')
 base=farm+op(0x7b,0x4003b59);it=loop16(a,base,LF17,'farm_plot','farm_finish');a.add(it);a.jump(0x39,'farm_next');fid=it+op(0x6f,0x0600351d);state=it+op(0x6f,0x0600351f)
 for val,kind,ctor,setter in [(4,'farm_pick',0x06003565,0x06003564),(6,'farm_harvest',0x0600356a,0x06003569)]:
  a.add(state+i16(val));a.jump(0x40,kind+'_skip');fert_reset66(a,fid);save14(a,'farm_id',fid);note14(a,kind+'_status');request17(a,'farm_change',msg16(ctor,(setter,fid)),0);a.mark(kind+'_skip')
 a.add(state+b'\x17');a.jump(0x40,'farm_growing');fert_reset66(a,fid)
 # Same seed list as the native crop chooser. Use the first available owned seed.
 seed=loop16(a,FC17+op(0x6f,0x06004fe6),LSEED17,'seeds','farm_next',1);a.add(seed);a.jump(0x39,'seed_next');sid=seed+op(0x6f,0x060003e4);a.add(sid+op(0x28,0x06004e35)+b'\x16\x6a');a.jump(0x43,'seed_next');save14(a,'farm_id',fid);request17(a,'farm_change',msg16(0x06003557,(0x06003554,fid),(0x06003556,sid)),0);a.mark('seed_next');next16(a,'seeds',1)
 a.mark('farm_growing')
 # Fertilize only the two native growth states; never picking, locked or another farm.
 a.add(state+b'\x18');a.jump(0x3b,'fertilize');a.add(state+b'\x19');a.jump(0x40,'farm_next');a.mark('fertilize');cfg=F17+op(0x7b,0x4003b75);a.add(cfg);a.jump(0x39,'farm_next')
 # LeftSec is a duration decremented by FarmWindow. Discount snapshot age conservatively.
 save14(a,'growth_left',it+op(0x6f,0x06003523)+b'\x69'+now14()+read17('farm_ready')+b'\x59\x59')
 farm_probe46(a,it,cfg)
 # Small fertilizer first whenever its full duration remains. If unavailable,
 # use large only when a full hour remains. Requery after every single dose.
 for label,field,minimum in [('small',0x04000569,1800),('large',0x0400056a,3600)]:
  num14(a,'growth_left');a.add(i16(minimum));a.jump(0x3f,label+'_done')
  num14(a,'growth_left');a.add(i16(minimum+300));a.jump(0x3d,label+'_done')
  iid=cfg+op(0x7b,field);a.add(iid);a.jump(0x39,label+'_done');a.add(iid+op(0x28,0x06004e35)+b'\x16\x6a');a.jump(0x43,label+'_done')
  # Check serialization BEFORE marking the attempt, so a blocked lane does
  # not silently consume the opportunity without sending anything.
  serial_guard47(a,'farm_change');fert_once66(a,it,fid,'farm_next',minimum);a.add(b'\x17\x0b');save14(a,'farm_id',fid)
  farm_action46(a,fid,iid);request17(a,'farm_change',msg16(0x06003560,(0x0600355b,fid),(0x0600355d,iid),(0x0600355f,b'\x07')),0);a.mark(label+'_done')
 a.mark('farm_next');next16(a,'farm_plot');a.jump(0x38,'farm_finish');a.mark('farm_stale46');details28(a,'why_farm46',s14('farm_stale46'),True);save14(a,'farm_ready',b'\x16');request17(a,'farm_data',send14(0x06003502),1);a.mark('farm_finish');farm_deadline58(a);save14(a,'farm_batch',b'\x16');done17(a,2)
 a.mark('work2');a.add(now14());num14(a,'cat_due27');a.jump(0x3c,'cat_due58');done17(a,4);a.mark('cat_due58');manual_busy18(a,['CatSpriteCatchWindow'],'worker_done');save14(a,'cat_ready',b'\x16');request17(a,'cat_data',send14(0x06003b32),3)
 a.mark('work3');fresh17(a,'cat_ready',12,'cat_finish');a.add(CAT17+op(0x7b,0x4003a36)+b'\x18');a.jump(0x40,'cat_start');request17(a,'cat_reward',send14(0x06003b49),2)
 a.mark('cat_start');a.add(CAT17+op(0x7b,0x4003a36));a.jump(0x3a,'cat_finish');a.add(F17+op(0x7b,0x4003b71));a.jump(0x39,'cat_finish');a.add(CAT17+op(0x7b,0x4003a3d));a.jump(0x39,'cat_finish')
 # Use native level-conditioned normal formula and native allowed batch size.
 formula=CC17+op(0x6f,0x06004f77)+b'\x16\x9a';a.add(formula);a.jump(0x39,'cat_finish');save14(a,'cat_formula',formula+op(0xa5,0x01000183));a.add(CAT17+op(0x7b,0x4003a39));a.jump(0x39,'cat_finish')
 request17(a,'cat_data',msg16(0x06003b46,(0x06003b43,read17('cat_formula')),(0x06003b45,CAT17+op(0x7b,0x4003a39))),4)
 a.mark('cat_finish');save14(a,'cat_due27',now14()+i16(60)+b'\x58');a.add(CAT17+op(0x7b,0x4003a36)+b'\x17');a.jump(0x40,'cat_due_done27');a.add(CAT17+op(0x7b,0x4003a37)+b'\x16\x6a');a.jump(0x43,'cat_due_done27');save14(a,'cat_due27',now14()+CAT17+op(0x7b,0x4003a37)+b'\x69\x58');a.mark('cat_due_done27');done17(a,4)
 for phase,typ in [(4,4),(6,5)]:
  a.mark('work'+str(phase));skip30(a,'town'+str(typ),(6 if typ==4 else 0,'worker_phase'),done='worker_done');manual_busy18(a,['ShopWindow','DailyShopWindow'],'worker_done');save14(a,'town_expect',i16(typ));save14(a,'town_ready',b'\x16');request17(a,'town_data',msg16(0x06002a08,(0x06002a07,i16(typ))),phase+1)
 for phase,typ,nextphase in [(5,4,6),(7,5,0)]:
  a.mark('work'+str(phase));skip30(a,'town'+str(typ),(6 if typ==4 else 0,'worker_phase'),done='worker_done');manual_busy18(a,['ShopWindow','DailyShopWindow'],'worker_done');q='town'+str(typ);save14(a,'waiting30_'+q,b'\x16');fresh17(a,'town_ready',60,q+'_stale');num14(a,'town_type');a.add(i16(typ));a.jump(0x40,q+'_stale');a.add(G17+op(0x6f,0x06005f24)+i16(typ));a.jump(0x40,q+'_stale')
  it=loop16(a,G17+op(0x6f,0x06005f34),LSHOP17,q,q+'_done');a.add(it);a.jump(0x39,q+'_next');a.add(it+op(0x6f,0x06002a15));a.jump(0x39,q+'_next');a.add(it+op(0x6f,0x06002a0f));a.jump(0x39,q+'_next');cost=it+op(0x6f,0x06002a0d);a.add(cost);a.jump(0x39,q+'_next');shop_cost48(a,cost);price=read17('shop_price48');currency=read17('shop_currency48')
  if typ==4:
   a.add(price);a.jump(0x39,q+'_allowed');a.add(currency+i16(1002));a.jump(0x40,q+'_next')
  else:
   # Identify the user-specified daily seed by its native localized item name.
   reward=it+op(0x6f,0x06002a0b);a.add(reward);a.jump(0x39,q+'_next');cfg=reward+op(0x6f,0x060003eb)+op(0x8c,0x01000183)+op(0x6f,0x0a0000ec)+op(0x28,0x2b0000cb);a.add(cfg);a.jump(0x39,q+'_next');a.add(cfg+op(0x7b,0x04000088)+op(0x28,0x06004dee)+s14('preg_seed_name')+op(0x28,0x0a000085));a.jump(0x39,q+'_next');a.add(it+op(0x6f,0x06002a11)+i16(999));a.jump(0x41,q+'_next');
  a.mark(q+'_allowed');a.add(price);a.jump(0x39,q+'_afford');a.add(currency+op(0x28,0x06004e35)+price+b'\x6a');a.jump(0x3c,q+'_has_money30');save14(a,'waiting30_'+q,b'\x17');shop_log45(a,'shop_money45',bid45=it+op(0x6f,0x06002a09));a.jump(0x38,q+'_next');a.mark(q+'_has_money30');a.mark(q+'_afford');a.add(it+op(0x6f,0x06002a0f)+b'\x69\x0b');a.add(price);a.jump(0x39,q+'_quantity');a.add(b'\x07\x6a'+currency+op(0x28,0x06004e35)+price+b'\x6a\x5b');a.jump(0x43,q+'_quantity');a.add(currency+op(0x28,0x06004e35)+price+b'\x6a\x5b\x69\x0b');a.mark(q+'_quantity');bid=it+op(0x6f,0x06002a09);save14(a,'town_buy_id',bid);save14(a,'town_expect',i16(typ));shop_log45(a,'shop_send45',bid45=bid,typ45=typ,qty45=b'\x07');request17(a,'town_buy',msg16(0x06002a31,(0x06002a2c,i16(typ)),(0x06002a2e,bid),(0x06002a30,b'\x07')),phase)
  a.mark(q+'_next');next16(a,q);a.mark(q+'_done');town_finish45(a,q);done17(a,nextphase);a.mark(q+'_stale');town_stale45(a,q,phase-1);a.jump(0x38,'worker_done')
 a.mark('worker_done')
