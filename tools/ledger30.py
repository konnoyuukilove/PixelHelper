# Server-confirmed daily completion ledger. All expiry values are absolute server
# reset endpoints derived from a fresh native daily-reset countdown.
FEATURES30='month shop world god summon tower mine_tools mine_energy pass common arena tasks catalog guild_sign guild_bargain quick friend farm_gifts town4 town5 fertilizer_ads phantom phantom_free'.split()
QUERY30={'month_data':'month','shop_data':'shop','world_data':'world','god_data':'god','summon_data':'summon','tower_data':'tower','pass_open':'pass','pass_data':'pass','common_list':'common','common_data':'common','arena_data':'arena','task_data':'tasks','activity_list':'catalog','guild_data27':'guild_bargain'}
NEXT30={'month_data':(2,'phase'),'shop_data':(6,'phase'),'world_data':(10,'adventure_phase'),'god_data':(12,'adventure_phase'),'summon_data':(16,'adventure_phase'),'tower_data':(20,'adventure_phase'),'pass_open':(8,'phase'),'common_list':(10,'phase'),'arena_data':(12,'phase'),'task_data':(4,'phase')}
FOCUS30={'month':4,'shop':4,'world':0,'god':0,'summon':0,'tower':0,'mine_tools':0,'mine_energy':0,'pass':4,'common':4,'arena':4,'tasks':4,'catalog':4,'guild_bargain':5}
MUT30={'month':'month','shop_diamond':'shop','shop_gift':'shop','shop_special':'shop','shop_supply':'shop','world_fight':'world','world_sweep':'world','god_fight':'god','god_rank':'god','access_data':'god','access_claim':'god','summon_daily':'summon','tower_ad_claim26':'tower','pass_task':'pass','pass_reward':'pass','common_reward':'common','arena_reward':'arena','task_daily':'tasks','task_week':'tasks','task_main':'tasks','guild_bargain27':'guild_bargain'}
def active30(a,feature):
 if feature not in FOCUS30:return
 set14(a,'active30',feature);save14(a,'lane30',i16(FOCUS30[feature]));save14(a,'focus_until30',now14()+i16(180)+b'\x58')
def release30(a,feature=None):
 q='release30_'+str(len(a.code))
 if feature:eq14(a,'active30',feature,q);a.jump(0x38,q+'_done');a.mark(q)
 set14(a,'active30','empty');save14(a,'focus_until30',b'\x16')
 if feature:a.mark(q+'_done')
def dayclock30(a,getter):
 q='dayclock30_'+str(len(a.code));left=b'\x04'+op(0x6f,getter)+b'\x69';a.add(left+b'\x16');a.jump(0x3e,q);a.add(left+i16(172800));a.jump(0x3d,q);save14(a,'reset30',now14()+left+b'\x58');a.mark(q)
def expiry30(a,feature):return read17('done30_'+feature)
def skip30(a,feature,state=None,done='end'):
 q='skip30_'+str(len(a.code));a.add(now14());num14(a,'done30_'+feature);a.jump(0x3f,q);a.add(now14());num14(a,'retry30_'+feature);a.jump(0x3c,q+'_run');a.mark(q)
 release30(a,feature)
 if state:save14(a,state[1],i16(state[0]))
 a.jump(0x38,done);a.mark(q+'_run')
def wake30(a):
 # Obtain the next real server-day endpoint at the boundary, instead of polling
 # completed daily features simply to find out whether a new day has started.
 q='wake30_'+str(len(a.code));num14(a,'reset30');a.jump(0x39,q);a.add(now14());num14(a,'reset30');a.jump(0x3f,q);save14(a,'quick_check',b'\x16');save14(a,'reset30',b'\x16');a.mark(q)
 get14(a,'active30');a.add(op(0x28,0x0a000290));a.jump(0x3a,q+'_done');a.add(now14());num14(a,'focus_until30');a.jump(0x3c,q+'_expire');save14(a,'service_turn',read17('lane30'));a.jump(0x38,q+'_done');a.mark(q+'_expire');release30(a);a.mark(q+'_done')
def complete30(a,feature):
 q='complete30_'+str(len(a.code));num14(a,'seen30_'+feature);a.jump(0x39,q+'_defer');a.add(now14());num14(a,'seen30_'+feature);a.add(b'\x59'+i16(600));a.jump(0x3c,q+'_defer');a.add(now14());num14(a,'reset30');a.jump(0x3c,q+'_defer')
 num14(a,'seen_reset30_'+feature);a.add(i16(10)+b'\x58');num14(a,'reset30');a.jump(0x3f,q+'_defer');num14(a,'seen_reset30_'+feature);a.add(i16(10)+b'\x59');num14(a,'reset30');a.jump(0x3d,q+'_defer');num14(a,'done30_'+feature);num14(a,'reset30');a.jump(0x3b,q+'_release');save14(a,'done30_'+feature,read17('reset30'));save14(a,'retry30_'+feature,b'\x16')
 details28(a,'why_daily30',join28(s14('daily_complete30'),s14('label30_'+feature),s14('daily_until30'),str28(read17('reset30'),'Int32')));daily_log30(a,'log_complete30')
 # A finished quota may have completed a task/pass mission. Recheck waiting
 # rewards once after this batch, without reopening already-complete rewards.
 for f in ['tasks','pass','common','arena']:
  if f!=feature:save14(a,'retry30_'+f,b'\x16')
 a.mark(q+'_release');release30(a,feature);a.jump(0x38,q+'_done');a.mark(q+'_defer');
 if feature!='quick':wait30(a,feature,3600)
 a.mark(q+'_done')
def wait30(a,feature,seconds=3600):
 q='wait_log30_'+str(len(a.code));a.add(now14());num14(a,'retry30_'+feature);a.jump(0x3f,q);details28(a,'why_daily30',join28(s14('daily_wait30'),s14('label30_'+feature)));daily_log30(a,'log_wait30');a.mark(q)
 save14(a,'retry30_'+feature,now14()+i16(seconds)+b'\x58');release30(a,feature)
def request30(a,kind):
 if kind in NEXT30:skip30(a,QUERY30[kind],NEXT30[kind])
 feature=QUERY30.get(kind,MUT30.get(kind))
 if feature:active30(a,feature)
def ackledger30(a):
 for kind,feature in QUERY30.items():
  q='seen30_'+str(len(a.code));eq14(a,'last_action',kind+'_status',q);a.jump(0x38,q+'_done');a.mark(q);save14(a,'seen30_'+feature,now14());save14(a,'seen_reset30_'+feature,read17('reset30'));a.mark(q+'_done')
 # Stop a failed batch from monopolizing the daily lane; its unresolved feature
 # is not marked complete and is retried on a separate deadline.
def fail30(a):
 for feature in FOCUS30:
  q='fail30_'+str(len(a.code));eq14(a,'active30',feature,q);a.jump(0x38,q+'_done');a.mark(q);wait30(a,feature,60);a.mark(q+'_done')
 save14(a,'catalog_wait30',b'\x17')
def cadence29(a,kind):
 request30(a,kind)
 # Awaiting progress/resources is not completion. These short-lived backoffs
 # are separate from daily completion and are invalidated by batch progress.
def rearm29(a):ackledger30(a)
def retry_cadence29(a):fail30(a)
def service_tail30(a):
 q='tail30_'+str(len(a.code));get14(a,'active30');a.add(op(0x28,0x0a000290));a.jump(0x3a,q);num14(a,'lane30');a.add(i16(4));a.jump(0x40,'services_done');a.mark(q)
def checked_end30(a,feature):
 # All reachable rewards were scanned. Missing/unmet rows remain waiting.
 q='checked_end30_'+str(len(a.code));num14(a,'waiting30_'+feature);a.jump(0x3a,q);complete30(a,feature);a.jump(0x38,q+'_end');a.mark(q);wait30(a,feature);a.mark(q+'_end')
def tasks_end30(a):
 base=T16+op(0x7b,0x4003fe2);save14(a,'waiting30_tasks',b'\x16')
 for j,field in enumerate([0x4003fe2,0x4003fe4,0x4003fe9]):
  it=loop16(a,T16+op(0x7b,field),LT16,'taskledger30_'+str(j),'taskledger30_done'+str(j));a.add(it);a.jump(0x39,'taskledger30_next'+str(j));a.add(it+op(0x6f,0x06000b43)+b'\x17');a.jump(0x40,'taskledger30_next'+str(j));save14(a,'waiting30_tasks',b'\x17');a.mark('taskledger30_next'+str(j));next16(a,'taskledger30_'+str(j));a.mark('taskledger30_done'+str(j))
 # Ready weekly boxes blocked by a stale receipt remain retryable, not day-complete.
 it=loop16(a,T16+op(0x7b,0x4003fe8),fl16(0x4003fe8),'boxledger82','boxledger82_done');a.add(it);a.jump(0x39,'boxledger82_next');a.add(it+op(0x6f,0x06000b50)+b'\x17');a.jump(0x40,'boxledger82_next');save14(a,'waiting30_tasks',b'\x17');a.mark('boxledger82_next');next16(a,'boxledger82');a.mark('boxledger82_done')
 checked_end30(a,'tasks')
def god_exhaust30(a):
 q='god_exhaust30_'+str(len(a.code));num14(a,'god_bonus30');a.jump(0x3a,q+'_wait');a.add(X18+op(0x7b,0x4004024)+b'\x17');a.jump(0x40,q+'_wait');a.add(X18+op(0x7b,0x4004026));a.jump(0x39,q+'_wait');fresh17(a,'access_ready',180,q+'_wait');a.add(i16(40066)+op(0x28,0x06004e35)+b'\x16\x6a');a.jump(0x3d,q+'_wait');a.add(ACCESS19);a.jump(0x39,q+'_wait');a.add(ACCESS19+op(0x6f,0x06002df2)+ACCESS19+op(0x6f,0x06002df4));a.jump(0x3f,q+'_wait');complete30(a,'god');a.jump(0x38,q+'_end');a.mark(q+'_wait');wait30(a,'god',3600);ad_deadline30(a,'god');a.mark(q+'_end')
def world_exhaust30(a):
 q='world_exhaust30_'+str(len(a.code));fresh17(a,'world_ready',180,q);a.add(B18+op(0x6f,0x06005cc7));a.jump(0x3a,q);complete30(a,'world');a.mark(q)
def quick_end30(a):
 q='quick_end30_'+str(len(a.code));a.add(op(0x28,0x0a0000bb)+op(0x7b,0x4003d45));a.jump(0x3a,q);a.add(op(0x28,0x0a0000bb)+op(0x7b,0x4003d41));a.jump(0x3a,q);complete30(a,'quick');a.mark(q)
def dynamic_key30(prefix,ident):return s14(prefix)+str28(ident)+op(0x28,0x0a0001cf)
def dynamic_seen30(a,ident):
 a.add(dynamic_key30('activity_seen_reset30',ident)+str28(read17('reset30'),'Int32')+op(0x28,0x06004ec1))
 a.add(dynamic_key30('activity_seen30',ident)+str28(now14(),'Int32')+op(0x28,0x06004ec1))
def dynamic_guard30(a,ident,skip):
 q='dynamic_guard30_'+str(len(a.code));a.add(pref_path30(dynamic_key30('activity_done30',ident))+s14('empty')+op(0x28,PREF_GET30)+b'\x25'+op(0x28,0x0a000290));a.jump(0x3a,q);a.add(op(0x28,0x0a00017f)+now14());a.jump(0x3d,skip);a.jump(0x38,q+'_end');a.mark(q);a.add(b'\x26');a.mark(q+'_end')
def dynamic_complete30(a,ident):
 q='dynamic_complete30_'+str(len(a.code));a.add(now14());num14(a,'reset30');a.jump(0x3c,q+'_wait');a.add(dynamic_key30('activity_seen_reset30',ident)+op(0x28,0x06004ec0)+str28(read17('reset30'),'Int32')+op(0x28,0x0a000085));a.jump(0x39,q+'_wait');a.add(dynamic_key30('activity_seen30',ident)+op(0x28,0x06004ec0)+b'\x25'+op(0x28,0x0a000290));a.jump(0x3a,q+'_missing');a.add(op(0x28,0x0a00017f)+i16(600)+b'\x58'+now14());a.jump(0x43,q+'_wait');a.add(pref_path30(dynamic_key30('activity_done30',ident))+str28(read17('reset30'),'Int32')+op(0x28,0x0a00020a)+op(0x28,PREF_SAVE30));a.jump(0x38,q+'_end');a.mark(q+'_missing');a.add(b'\x26');a.mark(q+'_wait');save14(a,'catalog_wait30',b'\x17');a.mark(q+'_end')
def activity_finish30(a,kind):
 q='activity_finish30_'+str(len(a.code));ident=read17('sea_id')
 if kind=='sea':
  a.add(A16+op(0x6f,0x060059a5));num14(a,'sea_id');a.jump(0x40,q+'_wait');a.add(A16+op(0x6f,0x06005a3f));a.jump(0x3a,q+'_wait')
 elif kind=='chain':
  a.add(H16+op(0x7b,0x4003a68));num14(a,'sea_id');a.jump(0x40,q+'_wait');a.add(H16+op(0x7b,0x4003a69)+b'\x16'+op(0x28,0x06004f0b));a.jump(0x43,q+'_wait')
 else:
  fresh17(a,'act_ready27',180,q+'_wait');num14(a,'act_wait30');a.jump(0x3a,q+'_wait')
 dynamic_complete30(a,ident);a.jump(0x38,q+'_end');a.mark(q+'_wait');save14(a,'catalog_wait30',b'\x17');a.mark(q+'_end')

def mine_ad_end30(a,phase):
 feature='mine_tools' if phase==20 else 'mine_energy';q='mine_ad_end30_'+str(len(a.code));fresh17(a,'mine_ad_ready26',180,q+'_wait');a.add(ACCESS19);a.jump(0x39,q+'_wait');a.add(ACCESS19+op(0x6f,0x06002df4));a.jump(0x39,q+'_wait');a.add(ACCESS19+op(0x6f,0x06002df2)+ACCESS19+op(0x6f,0x06002df4));a.jump(0x3f,q+'_wait');complete30(a,feature);a.jump(0x38,q+'_end');a.mark(q+'_wait');wait30(a,feature,3600);ad_deadline30(a,feature);a.mark(q+'_end')
# Queries in these families share protocols but never share completion keys.
QUERY30.update({'quick_data':'quick','friend_data':'friend'})
_oldrequest30=request30
def request30(a,kind):
 _oldrequest30(a,kind)
 if kind in {'mine_ad_data26','mine_ad_claim26'}:
  q='mine_start30_'+str(len(a.code));num14(a,'mine_ad_item26');a.add(i16(1026));a.jump(0x40,q);active30(a,'mine_tools');a.jump(0x38,q+'_end');a.mark(q);active30(a,'mine_energy');a.mark(q+'_end')
 if kind in {'sea_data','chain_data','act_data27','act_chain27','sea','sea_box','chain','act_claim27','act_chain_claim27','act_box27'}:active30(a,'catalog')
_oldackledger30=ackledger30
def ackledger30(a):
 _oldackledger30(a)
 for kind in ['mine_ad_data26']:
  q='mine_seen30_'+str(len(a.code));eq14(a,'last_action',kind+'_status',q);a.jump(0x38,q+'_end');a.mark(q);num14(a,'mine_ad_item26');a.add(i16(1026));a.jump(0x40,q+'_energy');save14(a,'seen30_mine_tools',now14());save14(a,'seen_reset30_mine_tools',read17('reset30'));a.jump(0x38,q+'_end');a.mark(q+'_energy');save14(a,'seen30_mine_energy',now14());save14(a,'seen_reset30_mine_energy',read17('reset30'));a.mark(q+'_end')
 for kind in ['sea_data','chain_data','act_data27','act_chain27']:
  q='act_seen30_'+str(len(a.code));eq14(a,'last_action',kind+'_status',q);a.jump(0x38,q+'_end');a.mark(q);dynamic_seen30(a,read17('expect_id'));a.mark(q+'_end')

def dispatch_deadline30(a):
 q='dispatch_deadline30_'+str(len(a.code));save14(a,'dispatch_due30',now14()+i16(300)+b'\x58')
 it=loop16(a,DINFO23+op(0x6f,0x060027fe),LDT23,q,q+'_done');a.add(it);a.jump(0x39,q+'_next');a.add(it+op(0x6f,0x060027eb)+b'\x17');a.jump(0x40,q+'_next');a.add(it+op(0x6f,0x060027ed));a.jump(0x39,q+'_next');due=now14()+it+op(0x6f,0x060027ed)+b'\x69\x58';a.add(due);num14(a,'dispatch_due30');a.jump(0x3c,q+'_next');save14(a,'dispatch_due30',due);a.mark(q+'_next');next16(a,q);a.mark(q+'_done')
QUERY30['farm_gifts']='farm_gifts'
FOCUS30.update({'farm_gifts':2,'town4':1,'town5':1})
_request_family30=request30
def request30(a,kind):
 _request_family30(a,kind)
 if kind in ['town_data','town_buy']:
  q='town_start30_'+str(len(a.code));num14(a,'town_expect');a.add(i16(4));a.jump(0x40,q);active30(a,'town4');a.jump(0x38,q+'_end');a.mark(q);active30(a,'town5');a.mark(q+'_end')
_ack_family30=ackledger30
def ackledger30(a):
 _ack_family30(a)
 q='town_seen30_'+str(len(a.code));eq14(a,'last_action','town_data_status',q);a.jump(0x38,q+'_end');a.mark(q);num14(a,'town_expect');a.add(i16(4));a.jump(0x40,q+'_seed');save14(a,'seen30_town4',now14());save14(a,'seen_reset30_town4',read17('reset30'));a.jump(0x38,q+'_end');a.mark(q+'_seed');save14(a,'seen30_town5',now14());save14(a,'seen_reset30_town5',read17('reset30'));a.mark(q+'_end')

# Daily completion must survive a process restart independently of any in-memory
# StoreComponent cache. Scope the native PlayerPrefs keys to the actual role.
def pref_path30(raw):return raw+s14('diag28_sep')+str28(op(0x28,0x0a0003f1)+op(0x7b,0x4003f46),'Int64')+op(0x28,0x0a0001cf)+op(0x28,0x0a0001cf)
def durable30(key):return key=='reset30' or key.startswith('done30_') or key in ['count','day','budget']
_get_memory30=get14
_save_memory30=save14
_inc_memory30=inc14
def get14(a,key):
 if not durable30(key):return _get_memory30(a,key)
 a.add(pref_path30(s14(key))+s14('empty')+op(0x28,PREF_GET30))
 if key in ['count','day','budget']:
  q='pref_legacy30_'+str(len(a.code));a.add(b'\x25'+op(0x28,0x0a000290));a.jump(0x39,q);a.add(b'\x26');_get_memory30(a,key);a.mark(q)
def mirror30(a,key):a.add(pref_path30(s14(key))+s14(key)+op(0x28,0x06004ec0)+op(0x28,0x0a00020a)+op(0x28,PREF_SAVE30))
def save14(a,key,value):
 _save_memory30(a,key,value)
 if durable30(key):mirror30(a,key)
def inc14(a,key):
 _inc_memory30(a,key)
 if durable30(key):mirror30(a,key)

def daily_log30(a,label):
 cap_log23(a);a.add(s14('log_req'));get14(a,'log_req');a.add(join28(str28(now14(),'Int32'),s14(label),s14('why_daily30')+op(0x28,0x06004ec0),s14('newline'))+op(0x28,0x0a0001cf)+op(0x28,0x06004ec1))

def mine_deadline30(a):
 save14(a,'mine_due27',now14()+i16(120)+b'\x58');q='mine_deadline30_'+str(len(a.code));num14(a,'mine_slots');a.add(b'\x19');a.jump(0x3f,q+'_done');a.add(MC19+op(0x6f,0x060060f2)+op(0x28,0x0a0003f1)+op(0x7b,0x4003f46));a.jump(0x40,q+'_done');save14(a,'mine_due27',now14()+i16(600)+b'\x58');base=MC19+op(0x6f,0x06006118);a.add(base);a.jump(0x39,q+'_done')
 for pos in [1,2,3]:
  nxt=q+'_'+str(pos);a.add(base+i16(pos)+op(0x6f,0x0a0015fe));a.jump(0x39,nxt);it=base+i16(pos)+op(0x6f,0x0a001135);a.add(it);a.jump(0x39,nxt);end=it+op(0x6f,0x06002f5c)+b'\x69';a.add(end+now14());a.jump(0x43,nxt);a.add(end);num14(a,'mine_due27');a.jump(0x3c,nxt);save14(a,'mine_due27',end);a.mark(nxt)
 a.mark(q+'_done')
def ad_deadline30(a,feature):
 q='ad_deadline30_'+str(len(a.code));
 if feature=='god':a.add(i16(40066)+op(0x28,0x06004e35)+b'\x16\x6a');a.jump(0x3d,q)
 fresh17(a,'access_ready' if feature=='god' else 'mine_ad_ready26',180,q);a.add(ACCESS19);a.jump(0x39,q);a.add(ACCESS19+op(0x6f,0x06002df8));a.jump(0x39,q);save14(a,'retry30_'+feature,now14()+ACCESS19+op(0x6f,0x06002df8)+b'\x69\x58');a.mark(q)
QUERY30['fertilizer_data']='fertilizer_ads'
NEXT30['fertilizer_data']=(18,'adventure_phase')
FOCUS30['fertilizer_ads']=0

def fertilizer_end30(a):
 q='fert_end30_'+str(len(a.code));fresh17(a,'fertilizer_ready',180,q+'_wait');num14(a,'fertilizer_left');a.jump(0x3a,q+'_wait');complete30(a,'fertilizer_ads');a.jump(0x38,q+'_done');a.mark(q+'_wait');wait30(a,'fertilizer_ads',3600);num14(a,'fertilizer_cd');a.jump(0x39,q+'_done');save14(a,'retry30_fertilizer_ads',now14()+read17('fertilizer_cd')+b'\x58');a.mark(q+'_done')

_request_credit30=request30
def request30(a,kind):
 if kind in ['god_data','god_fight']:
  q='credit30_'+str(len(a.code));a.add(i16(40066)+op(0x28,0x06004e35)+b'\x16\x6a');a.jump(0x43,q);save14(a,'god_bonus30',b'\x16');save14(a,'retry30_god',b'\x16');a.mark(q)
  num14(a,'god_bonus_reset30');a.add(i16(10)+b'\x58');num14(a,'reset30');a.jump(0x3c,q+'_same_day');save14(a,'god_bonus30',b'\x16');a.mark(q+'_same_day')
 _request_credit30(a,kind)
def bonus_guard30(a):
 q='bonus_guard30_'+str(len(a.code));num14(a,'god_bonus30');a.jump(0x39,q);elapsed14(a,'god_bonus30',5,'adv_done');a.jump(0x38,'god_done');a.mark(q)
