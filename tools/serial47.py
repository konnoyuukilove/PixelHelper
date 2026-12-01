# All automatic requests run on the native Unity timer in one finite batch.
# No worker threads touch game objects; dispatch's protocol context remains
# separate only for reply compatibility, never for concurrent task execution.
FAMILY47={}
def group47(rep,lane,kinds):
 for k in kinds.split():FAMILY47[k]=(rep,lane)
group47('quick_data',-1,'quick_data quick_paid quick_ad')
group47('afk_data',-1,'afk_data afk')
group47('friend_data',-1,'friend_data friend')
group47('farm_data',1,'farm_data farm_change farm_pick farm_harvest')
group47('cat_data',1,'cat_data cat_reward')
group47('town_data',1,'town_data town_buy')
group47('coin20_data',-1,'coin20_data coin20_claim')
group47('daily_data',0,'daily_data daily_sweep')
group47('world_data',0,'world_data world_fight world_sweep')
group47('god_data',0,'god_data god_fight god_rank god_ad access_data access_claim')
group47('brave_data',0,'brave_data brave_sweep')
group47('summon_data',0,'summon_data summon_daily')
group47('fertilizer_data',0,'fertilizer_data')
group47('tower_data',0,'tower_data tower_ad_claim26')
group47('mine_ad_data26',0,'mine_ad_data26 mine_ad_claim26')
group47('farm19_data',2,'farm19_data farm_ad')
group47('farm_gifts',2,'farm_gifts farm_gift')
group47('forge_data',2,'forge_data forge')
group47('mine_self',2,'mine_self mine_friends mine_detail mine_snatch mine_collect27')
group47('dispatch_data',3,'dispatch_data dispatch_send dispatch_refresh dispatch_claim dispatch_speed')
group47('month_data',4,'month_data month')
group47('task_data',4,'task_data task_daily task_week task_main')
group47('shop_data',4,'shop_data shop_diamond shop_gift shop_special shop_supply')
group47('pass_open',4,'pass_open pass_data pass_task pass_reward')
group47('common_list',4,'common_list common_data common_reward')
group47('arena_data',4,'arena_data arena_reward')
group47('activity_list',4,'activity_list sea_data sea sea_box chain_data chain act_data27 act_claim27 act_chain27 act_chain_claim27 act_box27')
group47('guild_data27',5,'guild_data27 guild_bargain27 guild_sign27')
group47('phantom_data31',6,'phantom_data31 phantom_draw31')

def serial_allowed47(a,rep,skip):
 q='serial_allow47_'+str(len(a.code));get14(a,'serial_family47');a.add(op(0x28,0x0a000290));a.jump(0x3a,q)
 eq14(a,'serial_family47',rep,q);a.jump(0x38,skip);a.mark(q)

def serial_guard47(a,kind):
 if kind=='advert':return # Entitlement reply belongs to the already-owned service.
 rep,lane=FAMILY47.get(kind,(kind,4));serial_allowed47(a,rep,'end')

def serial_note47(a,label):
 details28(a,'serial_note47',join28(s14(label),s14('serial_family47')+op(0x28,0x06004ec0)),True)

def serial_release47(a):
 q='serial_release47_'+str(len(a.code));get14(a,'serial_family47');a.add(op(0x28,0x0a000290));a.jump(0x3a,q)
 serial_note47(a,'serial_end47');set14(a,'serial_family47','empty');save14(a,'serial_started47',b'\x16');release30(a);a.mark(q)

_request_before47=request30
def request30(a,kind):
 serial_guard47(a,kind);_request_before47(a,kind)
 if kind=='advert':return
 rep,lane=FAMILY47.get(kind,(kind,4));q='serial_request47_'+str(len(a.code))
 eq14(a,'serial_family47',rep,q)
 set14(a,'serial_family47',rep);save14(a,'serial_lane47',b'\x15' if lane<0 else i16(lane));save14(a,'serial_started47',now14());serial_note47(a,'serial_begin47')
 a.mark(q)

_wake_before47=wake30
def wake30(a):
 # Existing focus/deadline bookkeeping is retained. The batch owner has the
 # final routing decision and cannot be preempted by other polling families.
 _wake_before47(a)
 q='serial_route47_'+str(len(a.code));get14(a,'serial_family47');a.add(op(0x28,0x0a000290));a.jump(0x3a,q)
 elapsed14(a,'serial_started47',180,q+'_route')
 serial_note47(a,'serial_timeout47');serial_release47(a);a.jump(0x38,q)
 a.mark(q+'_route');num14(a,'serial_lane47');a.add(b'\x16');a.jump(0x3f,q)
 save14(a,'service_turn',read17('serial_lane47'));a.mark(q)

def serial_quiet47(a):
 # A send jumps past this point. Keep ownership while any reply is pending.
 q='serial_quiet47_'+str(len(a.code))
 for key in ['pending','dispatch32_pending','park27_pending']:
  get14(a,key);a.add(op(0x28,0x0a000290));a.jump(0x39,q)
 serial_release47(a);a.mark(q)

def serial_dispatch47(a):
 q='serial_dispatch47_'+str(len(a.code));get14(a,'pending');a.add(op(0x28,0x0a000290));a.jump(0x39,q)
 get14(a,'dispatch32_pending');a.add(op(0x28,0x0a000290));a.jump(0x3a,q)
 a.add(dispatch_lane32())
 get14(a,'dispatch32_pending');a.add(op(0x28,0x0a000290));a.jump(0x39,'end')
 a.mark(q)

_dispatch_before47=dispatch_lane32
def dispatch_lane32(force=False):
 a=IL();serial_allowed47(a,'dispatch_data','end')
 get14(a,'pending');a.add(op(0x28,0x0a000290));a.jump(0x39,'end')
 a.add(_dispatch_before47(force));a.mark('end');return a.finish()

_RELEASE_FEATURE47={'quick':'quick_data','friend':'friend_data','month':'month_data','tasks':'task_data','shop':'shop_data','pass':'pass_open','common':'common_list','arena':'arena_data','catalog':'activity_list','world':'world_data','god':'god_data','summon':'summon_data','tower':'tower_data','fertilizer_ads':'fertilizer_data','mine_tools':'mine_ad_data26','mine_energy':'mine_ad_data26','farm_gifts':'farm_gifts','town4':'town_data','town5':'town_data','guild_sign':'guild_data27','guild_bargain':'guild_data27','phantom':'phantom_data31','phantom_free':'phantom_data31'}
def serial_finish_family47(a,rep):
 q='serial_finish47_'+str(len(a.code));eq14(a,'serial_family47',rep,q);a.jump(0x38,q+'_end');a.mark(q);serial_release47(a);a.mark(q+'_end')
_release_before47=release30
def release30(a,feature=None):
 _release_before47(a,feature)
 if feature in _RELEASE_FEATURE47:serial_finish_family47(a,_RELEASE_FEATURE47[feature])
