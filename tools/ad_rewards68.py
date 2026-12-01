# Discover resource ad routes from the same config the native obtain-way UI uses.
# ResourceTipsListConfig.item is the resource. ItemIdList in the response is the
# list of usable inventory packages, NOT a response resource identifier.
# Expand.Cast<T> returns IEnumerable<T>; materialize with real ToArray<T>.
AD68_CONFIG=op(0x28,0x2b0000fe)+op(0x6f,0x0a0004aa)+op(0x28,0x2b0001d9)+op(0x28,AD69_TOARRAY)
AD69_RESOURCE=0x02000001+next(j for j,t in enumerate(p.net.mdtables.TypeDef.rows) if str(t.TypeName)=='ResourceTipsListConfig')
MAIL68=inst16('MailData');MAIL68_LIST=gl16(0x06006084);MAIL68_ITEMS=gl16(0x0600096f)
AD68_QUERY=handler14('36902');AD68_CLAIM=handler14('36904')
AD68_NEW={31703:'ad_mail68',32021:'ad_task68'}
ACK27.update(AD68_NEW);ACK27_RVAS.update(handler14(str(v)) for v in AD68_NEW)
group47('access_all68',7,'ad_query68 ad_claim68 ad_mail68 ad_summon_query68 ad_summon68')
group47('task_data',4,'ad_task68')
COOL58.append('access_all68')

def ad_key68(ident,prefix='ad_due68'):return pref_path30(join28(s14(prefix),str28(ident)))
def ad_read68(a,ident,prefix='ad_due68'):
 q='ad_read68_'+str(len(a.code));a.add(ad_key68(ident,prefix)+s14('empty')+op(0x28,PREF_GET30)+b'\x25'+op(0x28,0x0a000290));a.jump(0x39,q+'_parse');a.add(b'\x26\x16');a.jump(0x38,q+'_end');a.mark(q+'_parse');a.add(op(0x28,0x0a00017f));a.mark(q+'_end')
def ad_save68(a,ident,until,prefix='ad_due68'):
 a.add(ad_key68(ident,prefix)+str28(until,'Int32')+op(0x28,0x0a00020a)+op(0x28,PREF_SAVE30))
def ad_reset68(a,ident):
 q='ad_reset68_'+str(len(a.code));num14(a,'reset30');a.add(now14());a.jump(0x3e,q+'_fallback');ad_save68(a,ident,read17('reset30'));a.jump(0x38,q+'_end');a.mark(q+'_fallback');ad_save68(a,ident,now14()+i16(3600)+b'\x58');a.mark(q+'_end')
def ad_request68(a,kind,action,phase):
 serial_guard47(a,kind)
 if kind=='ad_query68':
  save14(a,'ad_gap81',now14()+i16(5)+b'\x58');details28(a,'ad_why68',join28(s14('ad_query_id81'),str28(read17('ad_item68'),'Int32')),True)
 save14(a,'ad_phase68',i16(phase));req16(a,kind,action,0,read17('ad_item68'))
def ad_resource68(a):
 q='ad_resource68';serial_allowed47(a,'access_all68','ad_done68')
 manual_busy18(a,['CommonObtainWayWindow','ResNotEnoughWindow','CommonADExchangeWindow'],'ad_done68')
 a.add(op(0x28,0x0a0004bb)+op(0x6f,0x060051a1));a.jump(0x39,'ad_done68')
 for phase68 in [1,2,3,4]:num14(a,'ad_phase68');a.add(i16(phase68));a.jump(0x3b,'ad_stage68_'+str(phase68))
 a.add(now14());num14(a,'ad_cycle_due68');a.jump(0x3f,'ad_done68')
 a.add(now14());num14(a,'ad_gap81');a.jump(0x3f,'ad_done68')
 save14(a,'ad_next68',now14()+i16(300)+b'\x58');a.add(AD68_CONFIG);a.jump(0x39,'ad_resources_end68')
 a.add(b'\x16\x0a');a.mark(q+'_loop');a.add(b'\x06'+AD68_CONFIG+b'\x8e\x69');a.jump(0x3c,'ad_resources_end68')
 cfg=AD68_CONFIG+b'\x06\x9a'+op(0x74,AD69_RESOURCE);a.add(cfg);a.jump(0x39,q+'_next');ident=cfg+op(0x7b,AD83_ITEM_FIELD)
 a.add(ident+b'\x16');a.jump(0x3e,q+'_next')
 # Existing specialized workers retain their own domain state and daily ledgers.
 for old68 in [1026,1039,40066]:a.add(ident+i16(old68));a.jump(0x3b,q+'_next')
 ad_read68(a,ident);a.add(now14());a.jump(0x3e,q+'_due')
 ad_read68(a,ident);num14(a,'ad_next68');a.jump(0x3c,q+'_next')
 save14(a,'ad_next68',ad_key68(ident)+s14('empty')+op(0x28,PREF_GET30)+op(0x28,0x0a00017f));a.jump(0x38,q+'_next')
 a.mark(q+'_due')
 #83: candidates are actual CommonADExchangeConfig entries; obtain-way lists are unrelated.
 # Retain the last confirmed progress while immediately re-querying the same
 # resource. A stale count must not authorize another grant. A new resource
 # or a later scheduled retry/day starts a fresh comparison window.
 a.add(ident);num14(a,'ad_item68');a.jump(0x40,q+'_new_context')
 ad_read68(a,ident);a.jump(0x39,q+'_same_context')
 a.mark(q+'_new_context');save14(a,'ad_after68',b'\x16');save14(a,'ad_before68',b'\x16')
 a.mark(q+'_same_context');save14(a,'ad_item68',ident);save14(a,'ad_ready68',b'\x16')
 # Set the native resource context exactly as its UI does. Never use packages.
 a.add(RC19+ident+op(0x7d,0x4003f9d));ad_save68(a,ident,now14()+i16(60)+b'\x58')
 ad_request68(a,'ad_query68',msg16(0x06002ded,(0x06002dec,ident)),1)
 a.mark(q+'_next');a.add(b'\x06\x17\x58\x0a');a.jump(0x38,q+'_loop')
 a.mark('ad_stage68_1');fresh17(a,'ad_ready68',15,'ad_stale68')
 a.add(RC19+op(0x7b,0x4003f9d));num14(a,'ad_item68');a.jump(0x40,'ad_stale68')
 way=ACCESS19;a.add(way);a.jump(0x39,'ad_missing68');a.add(way+op(0x6f,0x06002df0)+b'\x18');a.jump(0x40,'ad_missing68')
 a.add(way+op(0x6f,0x06002df4));a.jump(0x39,'ad_missing68')
 a.add(way+op(0x6f,0x06002df2)+way+op(0x6f,0x06002df4));a.jump(0x3c,'ad_exhausted68')
 a.add(way+op(0x6f,0x06002df8)+b'\x16');a.jump(0x3d,'ad_cooldown68')
 num14(a,'ad_after68');a.jump(0x39,'ad_send68');a.add(way+op(0x6f,0x06002df2));num14(a,'ad_before68');a.jump(0x3d,'ad_send68')
 ad_save68(a,read17('ad_item68'),now14()+i16(60)+b'\x58');details28(a,'ad_why68',s14('ad_nochange68'),True);a.jump(0x38,'ad_resource_finish68')
 a.mark('ad_send68');save14(a,'ad_before68',way+op(0x6f,0x06002df2));ad_save68(a,read17('ad_item68'),now14()+i16(60)+b'\x58')
 details28(a,'ad_why68',join28(s14('ad_claim_note68'),str28(read17('ad_item68'),'Int32')),True)
 ad_request68(a,'ad_claim68',msg16(0x06002e12,(0x06002e0f,read17('ad_item68')),(0x06002e11,b'\x18')),1)
 a.mark('ad_cooldown68');ad_save68(a,read17('ad_item68'),now14()+way+op(0x6f,0x06002df8)+b'\x69\x58');a.jump(0x38,'ad_resource_finish68')
 a.mark('ad_exhausted68');ad_reset68(a,read17('ad_item68'));a.jump(0x38,'ad_resource_finish68')
 a.mark('ad_missing68');ad_reset68(a,read17('ad_item68'));details28(a,'ad_why68',join28(s14('ad_no_way81'),str28(read17('ad_item68'),'Int32')),True);a.jump(0x38,'ad_resource_finish68')
 a.mark('ad_stale68');ad_save68(a,read17('ad_item68'),now14()+i16(60)+b'\x58')
 a.mark('ad_resource_finish68');save14(a,'ad_phase68',b'\x16');serial_finish_family47(a,'access_all68');a.jump(0x38,'ad_done68')
 a.mark('ad_resources_end68');save14(a,'ad_phase68',b'\x18');a.mark('ad_stage68_2');ad_mail68(a)
 a.mark('ad_stage68_3');ad_summon68(a)
 a.mark('ad_stage68_4');ad_summon_claim68(a)
 a.mark('ad_cycle_end68');save14(a,'ad_phase68',b'\x16');save14(a,'ad_cycle_due68',read17('ad_next68'));serial_finish_family47(a,'access_all68');a.mark('ad_done68')

def ad_mail68(a):
 manual_busy18(a,['MailWindow','MailDetailWindow'],'ad_done68');base=MAIL68+op(0x6f,0x06006084)
 it=loop16(a,base,MAIL68_LIST,'ad_mail_loop68','ad_mail_end68');a.add(it);a.jump(0x39,'ad_mail_next68')
 a.add(it+op(0x6f,0x0600096d)+b'\x17');a.jump(0x40,'ad_mail_next68')
 a.add(it+op(0x6f,0x06000971));a.jump(0x3a,'ad_mail_next68')
 expiry=it+op(0x6f,0x06000975);a.add(expiry+b'\x16\x6a');a.jump(0x3e,'ad_mail_live68');a.add(expiry+now14()+b'\x6a');a.jump(0x3e,'ad_mail_next68');a.mark('ad_mail_live68')
 items=it+op(0x6f,0x0600096f);a.add(items);a.jump(0x39,'ad_mail_next68');a.add(items+op(0x6f,MAIL68_ITEMS[0]));a.jump(0x39,'ad_mail_next68')
 ident=it+op(0x6f,0x0600096b);ad_read68(a,ident,'ad_mail_due68');a.add(now14());a.jump(0x3d,'ad_mail_next68')
 ad_save68(a,ident,now14()+i16(300)+b'\x58','ad_mail_due68');save14(a,'ad_mail_id68',ident)
 ad_request68(a,'ad_mail68',msg16(0x0600099b,(0x0600099a,ident)),2)
 a.mark('ad_mail_next68');next16(a,'ad_mail_loop68');a.mark('ad_mail_end68');save14(a,'ad_phase68',b'\x19')

def ad_summon68(a):
 manual_busy18(a,['SummonWindow','SummonResultWindow','SummonTenWindow'],'ad_done68')
 a.add(now14());num14(a,'ad_summon_due68');a.jump(0x3f,'ad_cycle_end68')
 save14(a,'ad_summon_due68',now14()+i16(60)+b'\x58');ad_request68(a,'ad_summon_query68',send14(0x06001059),4)
def ad_summon_claim68(a):
 manual_busy18(a,['SummonWindow','SummonResultWindow','SummonTenWindow'],'ad_done68')
 fresh17(a,'ad_summon_ready68',15,'ad_cycle_end68');a.add(U18+op(0x6f,0x060062ff)+b'\x17');a.jump(0x40,'ad_summon_end68')
 ad_request68(a,'ad_summon68',msg16(0x0600106e,(0x0600106d,b'\x16')),3)
 a.mark('ad_summon_end68');save14(a,'ad_summon_due68',read17('ad_summon_next81'));a.jump(0x38,'ad_cycle_end68')

_owned68=owned19
def owned19(rv,kind):
 a=IL()
 for active68 in ({AD68_QUERY:['ad_query68'],AD68_CLAIM:['ad_claim68'],handler14('33502'):['ad_summon_query68'],handler14('33504'):['ad_summon68']}.get(rv,[])):
  q='owns68_'+active68;eq14(a,'pending',active68,q);a.jump(0x38,q+'_next');a.mark(q);a.add(owns_reply18(active68));a.jump(0x38,'owns_done68');a.mark(q+'_next')
 a.add(_owned68(rv,kind));a.mark('owns_done68');return a.finish()
_obs68=observe_ads26
def observe_ads26(rv):
 c=_obs68(rv);a=IL()
 if rv==AD68_QUERY:
  eq14(a,'pending','ad_query68','query');a.jump(0x38,'end');a.mark('query');save14(a,'ad_ready68',now14())
 a.mark('end');return c+a.finish()
_ack68=ack_ads26
def ack_ads26(rv):
 a=IL();routes={AD68_QUERY:'ad_query68',AD68_CLAIM:'ad_claim68',handler14('33502'):'ad_summon_query68',handler14('33504'):'ad_summon68'}
 if rv not in routes:return _ack68(rv)
 kind=routes[rv];eq14(a,'pending',kind,'owned');a.add(_ack68(rv));a.jump(0x38,'end');a.mark('owned')
 if kind=='ad_query68':save14(a,'ad_phase68',b'\x17')
 elif kind=='ad_claim68':
  info=b'\x04'+op(0x6f,0x06002e13);a.add(info);a.jump(0x39,'end');a.add(info+op(0x6f,0x06002df0)+b'\x18');a.jump(0x40,'end')
  a.add(info+op(0x6f,0x06002df2));num14(a,'ad_before68');a.jump(0x43,'unchanged')
  # An authoritative exhausted ACK needs no extra final query.
  a.add(info+op(0x6f,0x06002df4)+b'\x16');a.jump(0x3e,'claim_more78')
  a.add(info+op(0x6f,0x06002df2)+info+op(0x6f,0x06002df4));a.jump(0x3f,'claim_more78')
  ad_reset68(a,read17('ad_item68'));save14(a,'ad_phase68',b'\x16');a.jump(0x38,'claim_end')
  a.mark('claim_more78');ad_save68(a,read17('ad_item68'),b'\x16');save14(a,'ad_after68',b'\x17');save14(a,'ad_phase68',b'\x16');a.jump(0x38,'claim_end')
  a.mark('unchanged');ad_save68(a,read17('ad_item68'),now14()+i16(60)+b'\x58');save14(a,'ad_phase68',b'\x16');a.mark('claim_end');save14(a,'ad_ready68',b'\x16')
 elif kind=='ad_summon_query68':save14(a,'ad_summon_ready68',now14());save14(a,'ad_phase68',b'\x1a')
 elif kind=='ad_summon68':
  rewards=b'\x04'+op(0x6f,0x06001077);a.add(rewards);a.jump(0x39,'end');a.add(rewards+op(0x6f,gl16(0x06001077)[0]));a.jump(0x39,'end')
  inc14(a,'summon_count');save14(a,'ad_summon_due68',b'\x16');save14(a,'ad_phase68',b'\x19')
 save14(a,'service_turn',i16(7));set14(a,'pending','empty');note14(a,'ready');a.mark('end');return a.finish()
_acknew68=ack27
def ack27(rv):
 if rv not in {handler14(str(v)) for v in AD68_NEW}:return _acknew68(rv)
 a=IL();kind=AD68_NEW[next(v for v in AD68_NEW if handler14(str(v))==rv)];eq14(a,'pending',kind,'owned');a.add(_acknew68(rv));a.jump(0x38,'end');a.mark('owned')
 if kind=='ad_mail68':a.add(b'\x04'+op(0x6f,0x0600099c));num14(a,'ad_mail_id68');a.jump(0x40,'end');save14(a,'service_turn',i16(7))
 else:phase16(a,2);save14(a,'retry30_tasks',b'\x16')
 set14(a,'pending','empty');note14(a,'ready');a.mark('end');return a.finish()

def ad_task68(a,it,kind,nextlabel):
 # Only native AdTask-marked unfinished rows, never arbitrary unmet quests.
 a.add(it+op(0x6f,0x06000b43));a.jump(0x3a,nextlabel);a.add(it+op(0x6f,0x06000b4b));a.jump(0x39,nextlabel)
 a.add(op(0x28,0x0a0004bb)+op(0x6f,0x060051a1));a.jump(0x39,nextlabel)
 ident=it+op(0x6f,0x06000b3f);ad_read68(a,ident,'ad_task_due68');a.add(now14());a.jump(0x3d,nextlabel)
 serial_guard47(a,'ad_task68' if kind=='task_daily' else 'task_main');ad_save68(a,ident,now14()+i16(300)+b'\x58','ad_task_due68')
 req16(a,'ad_task68' if kind=='task_daily' else 'task_main',msg16(0x06000be0 if kind=='task_daily' else 0x06000b84,(0x06000bdf if kind=='task_daily' else 0x06000b83,ident)),4,ident)
