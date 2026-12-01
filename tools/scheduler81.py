# Materialize the resource config once only when a new scan can actually run.
_AD81_ARRAY=AD68_CONFIG
AD68_CONFIG=b'\x09'
_ad81=ad_resource68
def ad_resource68(a):
 serial_allowed47(a,'access_all68','ad_done68')
 for stage81 in [1,2,3,4]:
  num14(a,'ad_phase68');a.add(i16(stage81));a.jump(0x3b,'ad_cache_ready81')
 a.add(now14());num14(a,'ad_cycle_due68');a.jump(0x3f,'ad_done68')
 a.add(now14());num14(a,'ad_gap81');a.jump(0x3f,'ad_done68')
 a.add(_AD81_ARRAY+b'\x0d');a.mark('ad_cache_ready81');_ad81(a)

# Empty daily ad responses are negative availability, not a successful reward.
# Keep them until the actual server reset instead of repeatedly probing hourly.
# A real cooldown-bearing type2 route still follows its native cooldown.
def no_way81(a,item):
 q='no_way81_'+str(len(a.code));num14(a,'reset30');a.add(now14());a.jump(0x3e,q+'_fallback')
 ad_save68(a,item,read17('reset30'),'ad_day_probe81');a.jump(0x38,q+'_done')
 a.mark(q+'_fallback');ad_save68(a,item,now14()+i16(3600)+b'\x58','ad_day_probe81');a.mark(q+'_done')
 details28(a,'ad_why68',join28(s14('ad_no_way81'),str28(item,'Int32')),True)
_skip81=skip30
def skip30(a,feature,state=None,done='end'):
 item={'mine_tools':1026,'mine_energy':1039,'god':40066}.get(feature)
 if item:
  q='daily_probe81_'+str(len(a.code))
  if feature=='god':a.add(i16(40066)+op(0x28,0x06004e35)+b'\x16\x6a');a.jump(0x42,q)
  ad_read68(a,i16(item),'ad_day_probe81');a.add(now14());a.jump(0x3e,q)
  release30(a,feature)
  if state:save14(a,state[1],i16(state[0]))
  a.jump(0x38,done);a.mark(q)
 _skip81(a,feature,state,done)
_mine_ad_end81=mine_ad_end30
def mine_ad_end30(a,phase):
 q='mine_absent81_'+str(len(a.code));fresh17(a,'mine_ad_ready26',180,q+'_native')
 a.add(ACCESS19);a.jump(0x3a,q+'_native');no_way81(a,i16(1026 if phase==20 else 1039));release30(a,'mine_tools' if phase==20 else 'mine_energy');a.jump(0x38,q+'_done')
 a.mark(q+'_native');_mine_ad_end81(a,phase);a.mark(q+'_done')
_god_exhaust81=god_exhaust30
def god_exhaust30(a):
 q='god_absent81_'+str(len(a.code));fresh17(a,'access_ready',180,q+'_native')
 a.add(ACCESS19);a.jump(0x3a,q+'_native');a.add(i16(40066)+op(0x28,0x06004e35)+b'\x16\x6a');a.jump(0x42,q+'_native')
 no_way81(a,i16(40066));release30(a,'god');a.jump(0x38,q+'_done');a.mark(q+'_native');_god_exhaust81(a);a.mark(q+'_done')

# The native response list contains usable inventory package ids. It does NOT
# echo the resource requested. Ownership is the serialized pending query kind.
def route_match29(a,target,reject,accept):
 a.jump(0x38,accept)

# All four daily-adventure quotas are fixed until the server day refresh.
# Keep unknown/incomplete snapshots retryable; only zero/zero closes the day.
def trial_deadline81(a,typ,data):
 q='trial_closed81_'+str(len(a.code));save14(a,'trial_due47_'+str(typ),now14()+i16(3600)+b'\x58')
 a.add(data);a.jump(0x39,q);a.add(data+op(0x6f,0x06002e3f)+i16(typ));a.jump(0x40,q)
 for getter in [0x06002e47,0x06002e4b]:a.add(data+op(0x6f,getter));a.jump(0x3a,q)
 num14(a,'reset30');a.add(now14());a.jump(0x3e,q);save14(a,'trial_due47_'+str(typ),read17('reset30'));a.mark(q)
_durable81=durable30
def durable30(key):return key in ['trial_due47_'+str(i) for i in range(1,5)] or _durable81(key)
_get14_81=get14
def get14(a,key):
 if key not in ['trial_due47_'+str(i) for i in range(1,5)]:return _get14_81(a,key)
 q='trial_legacy81_'+str(len(a.code));a.add(pref_path30(s14(key))+s14('empty')+op(0x28,PREF_GET30)+b'\x25'+op(0x28,0x0a000290));a.jump(0x39,q);a.add(b'\x26');_get_memory30(a,key);a.mark(q)

# Stop refreshing guild data once both the daily sign-in and authorized bargain
# purchase are already finished. A not-yet-bought moving price stays live.
_complete81=complete30
def complete30(a,feature):
 _complete81(a,feature)
 if feature!='guild_bargain':return
 q='guild_closed81_'+str(len(a.code));num14(a,'reset30');a.add(now14());a.jump(0x3e,q)
 guild=G17+op(0x6f,0x06005f14);a.add(guild);a.jump(0x39,q);a.add(guild+op(0x6f,0x06002609));a.jump(0x3a,q)
 ad_save68(a,b'\x16',read17('reset30'),'guild_day_closed81');save14(a,'guild_base_due80',read17('reset30'));a.mark(q)
_guild81=guild27
def guild27(a):
 q='guild_wait_day81_'+str(len(a.code));ad_read68(a,b'\x16','guild_day_closed81');a.add(now14());a.jump(0x3d,q)
 _guild81(a);a.mark(q)

# Summon info supplies its actual RefreshLeftSec. A non-ad quote cannot become
# an ad quote before that refresh, so do not probe it every five minutes.
def summon_deadline81(a):
 q='summon_deadline81_'+str(len(a.code));save14(a,'ad_summon_next81',now14()+i16(3600)+b'\x58')
 num14(a,'reset30');a.add(now14());a.jump(0x3e,q+'_refresh');save14(a,'ad_summon_next81',read17('reset30'))
 a.mark(q+'_refresh');a.add(b'\x04'+op(0x6f,0x06001061)+b'\x16');a.jump(0x3e,q+'_done')
 save14(a,'ad_summon_next81',now14()+b'\x04'+op(0x6f,0x06001061)+b'\x69\x58');a.mark(q+'_done')
_observe18_81=observe18
def observe18(opcode):
 c=_observe18_81(opcode)
 if opcode!=33502:return c
 a=IL();summon_deadline81(a);a.add(b'\x04'+op(0x6f,0x0600105f)+b'\x17');a.jump(0x3b,'available81')
 save14(a,'ad_summon_due68',read17('ad_summon_next81'));a.mark('available81');return c+a.finish()
# Persist the actual next-ad-summon deadline across game restarts as well.
_durable_summon81=durable30
def durable30(key):return key=='ad_summon_due68' or _durable_summon81(key)
_get14_summon81=get14
def get14(a,key):
 if key!='ad_summon_due68':return _get14_summon81(a,key)
 q='summon_legacy81_'+str(len(a.code));a.add(pref_path30(s14(key))+s14('empty')+op(0x28,PREF_GET30)+b'\x25'+op(0x28,0x0a000290));a.jump(0x39,q);a.add(b'\x26');_get_memory30(a,key);a.mark(q)
_ack27_mail81=ack27
def ack27(rv):
 c=_ack27_mail81(rv)
 if rv!=handler14('31703'):return c
 a=IL();eq14(a,'pending','ad_mail68','owned81');a.jump(0x38,'done81');a.mark('owned81')
 a.add(b'\x04'+op(0x6f,0x0600099c));num14(a,'ad_mail_id68');a.jump(0x40,'done81')
 num14(a,'reset30');a.add(now14());a.jump(0x3e,'fallback81');ad_save68(a,read17('ad_mail_id68'),read17('reset30'),'ad_mail_due68');a.jump(0x38,'done81')
 a.mark('fallback81');ad_save68(a,read17('ad_mail_id68'),now14()+i16(3600)+b'\x58','ad_mail_due68');a.mark('done81');return a.finish()+c
