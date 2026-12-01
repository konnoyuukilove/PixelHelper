from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'toolchain/python'))
import dnfile
from functools import lru_cache
from dncil.cil.body.reader import read_method_body_from_bytes
r=Path(__file__).resolve().parents[1];p=dnfile.dnPE(str(r/'build/runtime.dll'));from collection_contract69 import invalid_collection_refs69
assert not invalid_collection_refs69(p),('nonexistent CLR collection methods',invalid_collection_refs69(p))
manifest=json.loads((r/'runtime_manifest.json').read_text());rows={x['original_rva']:x for x in manifest['methods']}
@lru_cache(None)
def method(rv):
 x=rows.get(rv) or next({'new_rva':h['rva'],'before':99999,'original_rva':rv} for h in manifest.get('helpers',[]) if h['rva']==rv);b=read_method_body_from_bytes(p.get_data(x['new_rva'],1000000));ins={i.offset:i for i in b.instructions};ks=list(ins);after={k:ks[j+1] if j+1<len(ks) else None for j,k in enumerate(ks)};return x,b,ins,after
_mailbody=read_method_body_from_bytes(p.get_data(0x6453c,10000));MAIL_INSTANCE=next(i.operand.value for i in _mailbody.instructions if i.opcode.name=='call' and i.operand.value>>24==10 and str(p.net.mdtables.MemberRef.rows[(i.operand.value&0xffffff)-1].Name)=='get_Instance')
@lru_cache(None)
def _baseline32():return dnfile.dnPE(str(r/'build/original.dll'))
X16={'phase','recover','expect_id','expect_group','expect_type','category','pass_index','common_index','entry_index','module_index','sea_id','cycle_at','loaded_common'}
X17=set('farm_batch worker_at worker_phase known_sea sea_left sea_box_count sea_box_max sea_until sea_ready chain_ready farm_ready farm_id growth_left cat_ready cat_formula town_ready town_type town_expect town_buy_id'.split())
X18=set('god_count god_ad_attempt god_rank_done reply_candidate reply_bg fast_only service_turn adventure_phase adventure_at trial_type world_ready god_ready brave_ready brave_id brave_index brave_best summon_ready summon_count summon_day summon_attempt summon_kind fertilizer_ready fertilizer_ad fertilizer_left fertilizer_cd tower_ad tower_left ads_id ads_left ads_ready'.split())
X19=set('extra_phase farm19_ready farm_ad_id farm_gift_id farm_gift_ready forge_ready mine_ready mine_slots mine_offset mine_target mine_detail_ready mine_retry_at mine_sent_at mine_sent_target access_ready main_request main_request_at main_recovered'.split())
X20=set('init20 farm20_at farm20_due farm20_due_id coin20_at coin20_phase log_req log_ack log_error log_count log_pending last_action'.split())
X23={'dispatch_at','dispatch_manual'}
X25={'activity_sending25','activity_entry25','activity_due25'}
X26={'mine_ad_ready26','mine_ad_item26','mine_ad_seen26','mine_ad_due26_20','mine_ad_due26_22','tower_ready26','coin_due26','tower_owner26','mine_ad_buy26','afk_retry26','afk_need26'}
X27=set('auto27 cat_owner27 god_owner27 cat_due27 guild_at27 guild_ready27 guild_due27 guild_day27 mine_due27 resume27 act_ready27 act_task27 act_box_id27 act_kind27 act_last27 act_last_at27'.split()) | {lane+'_'+key for lane in ['park27','resume27'] for key in 'pending sent recover expect_id expect_group expect_type last_action'.split()}
X28=set('poll29_month_data poll29_task_data poll29_shop_data poll29_pass_open poll29_common_list poll29_arena_data poll29_world_data poll29_god_data poll29_summon_data poll29_tower_data mine_owner28 god_due28 diag28_at why_god28 why_mine28 why_activity28 why_way28'.split())
X30=set('reset30 active30 lane30 focus_until30 why_daily30 god_before30 dispatch_due30 catalog_wait30 act_wait30 role30 god_bonus30 god_bonus_before30 god_bonus_reset30 access_buy30'.split()) | {prefix+feature for feature in 'month shop world god summon tower mine_tools mine_energy pass common arena tasks catalog guild_sign guild_bargain quick friend farm_gifts town4 town5 fertilizer_ads phantom phantom_free'.split() for prefix in ['done30_','retry30_','seen30_','seen_reset30_','waiting30_']}
X31=set('phantom_phase31 phantom_ready31 phantom_left31 phantom_cd31 phantom_type31 phantom_single_id31 phantom_single_price31 phantom_ten_id31 phantom_ten_price31 phantom_before31 phantom_qty31 phantom_paid31 phantom_free_used31 phantom_day31 phantom_owner31 phantom_last_draw31'.split())
X32={'dispatch32_sent', 'dispatch32_expect_group', 'dispatch32_running', 'dispatch32_recover', 'dispatch32_saved_expect_id', 'dispatch32_expect_id', 'dispatch32_saved_expect_group', 'dispatch32_saved_recover', 'dispatch32_saved_sent', 'dispatch32_saved_pending', 'dispatch32_pending', 'dispatch32_saved_expect_type', 'dispatch32_expect_type', 'dispatch32_saved_last_action', 'dispatch32_quota_before', 'dispatch32_ack', 'dispatch32_last_action', 'dispatch32_enabled'}
X34=set('pump_pending34 pump_at34 activity_manual_until34 mine_hold34 phantom_free_due34'.split())
K=lambda n:('egskip_daily58_' if n in {'farm_next58','trace_action58','trace_at58'} or n.startswith('cool58_') else 'egskip55_' if n in {'guild_schema55','guild_buy_day55','guild_buy_price55','guild_bought_day55'} else 'egskip_daily48_' if n in {'done30_town4','done30_town5'} else 'egskip48_' if n in {'shop_price48','shop_currency48','last_ui52','last_ui_at52','scheduler_busy52'} else 'egskip47_' if n in {'ore_mark50','ore_mark_want50','ore_mark_text50','ore_prev49','ore_nonce49'} else 'egskip46_' if n.startswith(('refine_',)) or n in {'ore_map49','ore_planraw49','ore_prev49','ore_nonce49','ore_seq49','ore_snap49','ore_tool49'} else 'egskip_ore45_' if n.startswith('ore_') else 'egskip_daily44_' if n in {'serial_note47', 'manor_check46', 'trial_due47_2', 'brave_due47', 'serial_started47', 'trial_due47_3', 'last_error46', 'trial_due47_4', 'why_farm46', 'trial_due47_1', 'serial_lane47', 'serial_family47'} else 'egskip_daily43_' if n in {'done30_town4','done30_town5'} else 'egskip_daily38_' if n=='mine_team_count38' else 'egskip_daily36_' if n=='mine_scan_until36' else 'egskip_daily21_' if n=='main_flight' else 'egskip_daily34_' if n in X34 else 'egskip_daily32_' if n in X32 else 'egskip_daily31_' if n in X31 else 'egskip_daily30_' if n in X30 else 'egskip_daily28_' if n in X28 else 'egskip_daily27_' if n in X27 else 'egskip_daily26_' if n in X26 else 'egskip_activity25_' if n in X25 else 'egskip_daily23_' if n in X23 else 'egskip_daily20_' if n in X20 else 'egskip_daily19_' if n in X19 else 'egskip_daily18_' if n in X18 else 'egskip_daily17_' if n in X17 else 'egskip_daily16_' if n in X16 else 'egskip_daily14_')+{'count': 'afk_count', 'budget': 'afk_budget', 'serial_family47': 'serial_family', 'serial_lane47': 'serial_lane', 'serial_started47': 'serial_started', 'serial_note47': 'serial_note', 'trial_due47_1': 'trial_due_1', 'trial_due47_2': 'trial_due_2', 'trial_due47_3': 'trial_due_3', 'trial_due47_4': 'trial_due_4', 'brave_due47': 'brave_due', 'manor_check46': 'manor_check', 'last_error46': 'last_error', 'why_farm46': 'why_farm'}.get(n,n)
# Other-family fixtures keep the new optional guild refresh asleep by default.
_old_key89=K
def K(n):return 'egskip89_trial_due_'+n[-1] if n.startswith('trial_due47_') else _old_key89(n)
BASE={'egskip82_migration82 ; 42':'1','egskip82_migration82 ; 43':'1','egskip80_guild_base_due':'1728000300',K('init20'):'1',K('farm20_at'):'1728000000',K('farm20_due'):'1728000030',K('coin20_at'):'1728000000',K('count'):'0',K('budget'):'0',K('quick_check'):'1728000000',K('afk_check'):'1728000000',K('friend_check'):'1728000000',K('day'):'480001',K('phase'):'16',K('cycle_at'):'1728000000',K('worker_at'):'1728000000',K('service_turn'):'4',K('dispatch_due30'):'1999999999'}
REQ={0x06000e75:'quick_data',0x06000e53:'afk_data'}
def run(mask,*,rv=0x8f0fc,store=None,gold=None,seconds=0,count=0,tickets=0,card=True,diamonds=100,challenged=0,top=None,locked=False,reset=20000*86400,now=1728000000,epoch=True,tasks=None,boss_left=10,boss_max=10,login=False,awards=True,ready=True,mail=None,reply_id=1,quick=0,price=0,ad=0,friends=None,reset_left=3600,full_prefix=False,fail_write=False,extra=None,reply=None,inventory=None,arg1=0,role=42,post_dispatch32=False,fail_dispatch32=False,fail_pump34=False,formation=None,hero_list=None,animals=None,arg0_override41=None,segment42=None,locals42=None,fail_store42=False,scene58=None,observed64=None,io_counts73=None,ui83=None,mine_preloaded86=True,wallet_value=None):
 finally_targets72=[]
 x,b,ins,after=method(rv);self=arg0_override41 if arg0_override41 is not None else {0x40041aa:False,0x40041ce:object() if ready else None};state=dict(BASE) if store is None else store
 if store is None:state[K('count')]=str(count)
 # Legacy tests assume roster data is warm; cold-refresh tests opt out explicitly.
 if mine_preloaded86 and rv==0x8f0fc:
  state['egskip86_power_ready']=str(now);state['egskip86_animals_ready']=str(now)
 if hero_list is None and formation is not None:
  hero_list=[{'HeroId':x['Id'],'Tier':x.get('Tier',1),'CurSkin':x.get('SkinId',0),'Power':100-i,'Attack':100-i} for i,x in enumerate(formation) if x and x.get('Id')]
 taskdata={0x4003fe8:[],0x4003fe2:tasks or [],0x4003fe4:[],0x4003fe9:[],'reset':reset}
 gold=gold if gold is not None else [{'left':0,'price':0,'type':0,'id':1},{'left':0,'price':20,'type':0,'id':2},{'left':0,'price':50,'type':0,'id':3}]
 coins={'list':gold};afk={0x4003d4b:False,0x4003d3c:seconds,0x4003d45:ad,0x4003d41:quick,0x4003d42:price,0x4003d32:999999};god={0x4004026:1,0x4004024:1,0x400402f:challenged,0x4004043:0,0x4004044:0};boss={'id':1,'left':boss_left,'max':boss_max};month={0x4003ea1:0,0x4003ea2:0};response={'InBattleHeroIdList':None,'State':1,'FriendTreasureList':[],'DiamondSummonLeftNum':0,'FreeSummonLeftSec':86400,'SingleSummonType':2,'SummonType':0,'SingleSummonConsume':None,'TenSummonConsume':None,'RewardShowList':[],'ChallengedTimes':0,'ItemIdList':[],'WayItemList':[],'PlayerBasicInfo':{'PlayerId':42},'ActyId':0,'CurNum':0,'CurBoxNum':0,'MaxBoxNum':0,'LeftRefreshSec':0,'ActyLeftSec':0,'reset':reset_left,'id':reply_id,'awards':[1] if awards else None,'login':login};general={0x4003aa7:not locked}
 globals={MAIL_INSTANCE:{'list':mail or []},0x0a000e53:taskdata,0x0a00045c:coins,0x0a0000bb:afk,0x0a0007b1:god,0x0a000971:boss,0x0a00047f:month,0x0a0000b6:general,0x0a0004bb:'vip',0x0a00048f:'items',0x0a00076f:'afkcontroller',0x0a000777:'godcontroller',0x0a000475:'mapcontroller',0x0a00060c:{0x4003bba:friends or [],0x4003bbc:0,0x4003bbd:100},0x0a00047e:'friendcontroller'}
 globals[0x0a0003f1]={0x4003f46:role}
 afk[0x4003d3a]=formation if formation is not None else [{'Id':1,'Pos':1,'Tier':1,'SkinId':0}]
 if reply:response.update(reply)
 models={'GuildBargainData':{'Bargained':0,'Bought':0,'ConsumeItemId':0,'CurPrice':0,'OriginalPrice':0,'CurDay':0,'BargainRefreshLeftSec':0,'ItemList':[]},'HeroData':{0x4003c9b:hero_list if hero_list is not None else [{'HeroId':1,'Tier':1,'CurSkin':0,'Power':100,'Attack':100}]},'DispatchData':{0x4003af3:None},'DispatchController':{},'ExchangeCoinData':{'ExchangeList':[],'list':[]},'SmithyData':{0x4003fb7:False},'SmithyController':{},'MineCaveData':{'FriendList':[],'PlayerId':42,'SnatchedTreasureDic':{}},'ResNotEnoughData':{'Way':None},'BattleData':{0x4003a09:False},'DailyTrialData':{0x4003aee:None},'BossBattleData':boss,'XWarData':god,'SummonData':{'SingleSummonType':2},'FubenData':{0x4003bd0:[],0x4003bcf:1,0x4003bd1:0},'FubenController':{},'FarmData':{0x4003b63:None,0x4003b71:[],0x4003b75:None},'FarmController':{'Seeds':[]},'CatSpriteData':{0x4003a36:1,0x4003a37:0,0x4003a38:0,0x4003a3c:0,0x4003a3d:[]},'CatSpriteController':{'Formula':[1,3600]},'GuildData':{'PlayerGuild':None,'ShopType':0,'ShopItemList':[]},'MonthSignUpData':month,'TaskData':taskdata,'ShopData':{0x4003fa9:2,0x4003fa4:None,0x4003fa5:None,0x4003fa6:None,0x4003fa7:[],0x4003f9e:[]},'PassportData':{0x4003f08:[],0x4003f09:None,0x4003f06:0},'CommonPassData':{0x4003ab0:[],0x4003aae:None},'ActivityData':{0x400387c:[],0x4003892:[],'ActyEntryId':0},'ChainPackData':{0x4003a68:0,0x4003a69:0,0x4003a6a:[]},'ChainPackController':{}}
 animal_owner38=str(next(t.TypeName for t in p.net.mdtables.TypeDef.rows if any(m.row_index==0x5e68 for m in t.MethodList)))
 models.setdefault(animal_owner38,{})['animals38']=animals or []
 if extra:
  for typ,values in extra.items():models.setdefault(typ,{}).update(values)
 if 'ResourceTipsListConfig' in models:
  for config81 in models['ResourceTipsListConfig'].values():
   if isinstance(config81,dict):config81.setdefault(0x04000248,[1])
 for typ,values in models.items():
  obj={'__type__':typ};obj.update(values);target=next(j+1 for j,t in enumerate(p.net.mdtables.TypeDef.rows) if str(t.TypeName)==typ)
  def compress16(n):return bytes([n]) if n<128 else bytes([(n>>8)|128,n&255]) if n<16384 else bytes([(n>>24)|192,(n>>16)&255,(n>>8)&255,n&255])
  for j,m in enumerate(p.net.mdtables.MemberRef.rows):
   if str(m.Name)=='get_Instance' and m.Class.table.name=='TypeSpec' and m.Class.row.Signature.value.endswith(b'\x12'+compress16(target<<2)):globals[0x0a000001+j]=obj
 if observed64 is not None:observed64.update(globals)
 stack=[];locals=dict(locals42 or {});actions=[];pc=b.header_size;stop=b.header_size+(x['daily_prefix_size'] if rv==0x8f0fc and not full_prefix else x['before'])
 if post_dispatch32:
  baseline=_baseline32();ob=read_method_body_from_bytes(baseline.get_data(rv,1000000));size=sum(5 if i.opcode.name=='ret' or i.opcode.name.endswith('.s') and i.opcode.name.startswith(('br','beq','bne','bge','bgt','ble','blt','leave')) else i.size for i in ob.instructions)
  pc=b.header_size+x['original_start']+size;stop=-1
 if segment42 is not None:pc=b.header_size+x['changed_start']+segment42[0];stop=b.header_size+x['changed_start']+segment42[1]
 # Full-segment snapshots execute a bounded per-grid loop (native cap 2048).
 for _ in range(30000+min(2048,len((extra or {}).get('MineData',{}).get('GridList',[])))*300):
  if pc==stop:assert not stack;return actions,state
  i=ins[pc];n=i.opcode.name;v=i.operand.value if hasattr(i.operand,'value') else i.operand;nxt=after[pc]
  if n=='nop':pass
  elif n=='ldloc.2':stack.append(locals[2])
  elif n=='stloc.2':locals[2]=stack.pop()
  elif n=='ldloc.3':stack.append(locals[3])
  elif n=='stloc.3':locals[3]=stack.pop()
  elif n=='ldloc.0':stack.append(locals[0])
  elif n=='ldloc.1':stack.append(locals[1])
  elif n=='stloc.1':locals[1]=stack.pop()
  elif n=='stloc.0':locals[0]=stack.pop()
  elif n=='ldarg.0':stack.append(self)
  elif n=='ldarg.2':stack.append(response if wallet_value is None else wallet_value)
  elif n=='ldarg.1':stack.append(arg1)
  elif n=='ldnull':stack.append(None)
  elif n=='ldstr':
   assert p.net.user_strings.get(v&0xffffff) is not None,('bad string token',hex(v),hex(pc),hex(rv))
   stack.append(p.net.user_strings.get(v&0xffffff).value)
  elif n.startswith('ldc.i4.') and n!='ldc.i4.s':stack.append(-1 if n.endswith('m1') else int(n.rsplit('.',1)[1]))
  elif n in ['ldc.i4','ldc.i4.s']:stack.append(v)
  elif n=='ldsfld' and v==0x40051db:stack.append('native_one_key')
  elif n=='ldfld':stack.append(stack.pop()[v])
  elif n=='stfld':value=stack.pop();stack.pop()[v]=value
  elif n=='dup':stack.append(stack[-1])
  elif n=='pop':stack.pop()
  elif n in ['conv.i8','conv.i4','conv.u8','conv.u4','conv.u','conv.i','box','unbox.any']:pass
  elif n in ['conv.r.un','conv.r4','conv.r8']:stack.append(float(stack.pop()))
  elif n=='ldlen':stack.append(len(stack.pop()))
  elif n=='newarr':stack.append([None]*stack.pop())
  elif n=='stelem.ref':value=stack.pop();idx=stack.pop();stack.pop()[idx]=value
  elif n in ['ldelem.ref','ldelem.u4','ldelem.i4']:idx=stack.pop();stack.append(stack.pop()[idx])
  elif n=='castclass':pass
  elif n=='isinst':obj=stack.pop();stack.append(obj if isinstance(obj,dict) and obj.get('type')==v else None)
  elif n=='ldftn':stack.append(v)
  elif n=='newobj':
   if v in [0x0a0000ab,0x0a00063b]:fn=stack.pop();target=stack.pop();stack.append({'fn':fn,'target':target})
   elif v in [0x0a0005e1,0x0a000636]:stack.append([])
   else:stack.append({'ctor':v})
  elif n in ['add','sub','div','or','mul']:
   y=stack.pop();z=stack.pop();stack.append(z+y if n=='add' else z-y if n=='sub' else (z/y if isinstance(z,float) or isinstance(y,float) else z//y) if n=='div' else z*y if n=='mul' else z|y)
  elif n in ['call','callvirt']:
   if any(h['token']==v and h['name'].endswith('CaptureMineAction') for h in manifest.get('helpers',[])):
    helper=next(h for h in manifest['helpers'] if h['token']==v)
    nested,state=run(mask,rv=helper['rva'],store=state,top=top,now=now,extra=extra,inventory=inventory,fail_write=fail_write)
    actions.extend(nested)
   elif v in globals:stack.append(globals[v])
   elif v==0x06005fc6:stack.pop();stack.pop();obj=stack.pop();stack.append(list(obj[0x4003c9b]) if obj[0x4003c9b] is not None else None)
   elif v==0x06005e68:stack.append(stack.pop()['animals38'])
   elif v==0x0a00033d:y=stack.pop();x=stack.pop();stack.append(min(x,y))
   elif v==0x0a00063c:
    comp=stack.pop();lst=stack.pop();lst.sort(key=lambda h:h['Power' if comp['fn']==0x60082d7 else 'Attack'],reverse=True)
   elif v in [0x0a0005e2,0x0a000639]:val=stack.pop();stack.pop().append(val)
   elif v==0x0a000f13:stack.pop().clear()
   elif v>>24==10 and str(p.net.mdtables.MemberRef.rows[(v&0xffffff)-1].Name)=='GetRange':
    count38=stack.pop();start38=stack.pop();stack.append(stack.pop()[start38:start38+count38])
   elif v==0x0a0000e1:
    path=stack.pop();bit=int(path.rsplit('feature',1)[1]) if 'feature' in path else 0;stack.append(epoch if bit in [262145,2097153,4194305] else bool(mask&bit) if bit else path in state)
   elif v==0x0a0000d9:stack.append(state[stack.pop()])
   elif v==0x0a000182:opts=stack.pop();sep=chr(stack.pop());s=stack.pop();stack.append([x for x in s.split(sep) if x] if opts==1 else s.split(sep))
   elif v==0x0a001979:stack.append(state[stack.pop()].splitlines())
   elif v==0x0a000050:value83=stack.pop();stack.pop()['active']=bool(value83)
   elif v in [0x0a000118,0x0a000309]:stack.append(stack.pop().get('active',True))
   elif v==0x0a00046d:
    stack.pop();stack.pop();child62=stack.pop();obj62=stack.pop();stack.append(obj62['children83'].get(child62) if isinstance(obj62,dict) and 'children83' in obj62 else obj62.get('mask62',{'active':False}) if child62=='Btn_listMask' else {'active':True})
   elif v==0x06006594:
    page71=stack.pop();more71,state71=run(mask,rv=0x98073,store=state,now=now,epoch=epoch,top=top,arg0_override41=page71,inventory=inventory,extra=models);actions.extend(more71)
   elif v==0x06006595:stack.pop()
   elif v==0x0a0007d6:stack.pop()
   elif v==0x06004ee2:stack.append((ui83 or {}).get(stack.pop()))
   elif v==0x0a000184:stack.append(stack.pop().get('parent87'))
   elif v==0x0a00018e:stack.append(stack.pop())
   elif v==0x0a00004f:stack.append(stack.pop())
   elif v==0x0a0000b8:stack.append(stack.pop()['name83'])
   elif v==0x0a0007c3:stack.append(stack.pop()['id83'])
   elif v==0x06006283:stack.pop();stack.pop();stack.append(models.get('SysHotdotClientConfig'))
   elif v==0x06004ec0:stack.append(state.get(stack.pop()))
   elif v==0x06004ec1:
    value=stack.pop();key=stack.pop()
    if fail_store42:
     eh=min((e for e in b.exception_handlers if e.try_start<=pc-b.header_size<e.try_end),key=lambda e:e.try_end-e.try_start);stack=['Injected optional logger error'];nxt=b.header_size+eh.handler_start
    else:state[key]=value
   elif v in [0x0a000085,0x0a000051]:y=stack.pop();z=stack.pop();stack.append((z is y) if v==0x0a000051 else z==y)
   elif v==0x0a000290:stack.append(stack.pop() in [None,''])
   elif v==0x0a00017f or (v>>24==10 and str(p.net.mdtables.MemberRef.rows[(v&0xffffff)-1].Name)=='Parse' and str(getattr(p.net.mdtables.MemberRef.rows[(v&0xffffff)-1].Class.row,'TypeName',''))=='Int64'):stack.append(int(stack.pop()))
   elif v==0x0a0000ec:stack.append(str(stack.pop()))
   elif v in [0x06004f0c,0x06004f0b]:stack.pop();stack.append(now)
   elif v==0x0a000052:stack.pop()
   elif v==0x0a0001cf:y=stack.pop();z=stack.pop();stack.append(str(z or '')+str(y or ''))
   elif str(p.net.mdtables.MemberRef.rows[(v&0xffffff)-1].Name)=='WriteAllText' if v>>24==10 else False:
    value=stack.pop();path=stack.pop()
    if io_counts73 is not None:io_counts73[path]=io_counts73.get(path,0)+1
    if fail_write:
     eh=next(e for e in b.exception_handlers if e.try_start<=pc-b.header_size<e.try_end);stack=['Injected PermissionError'];nxt=b.header_size+eh.handler_start
    else:
     if path.endswith('daily-status.txt'):state['status']=value
     state[path]=value
   elif v>>24==10 and str(p.net.mdtables.MemberRef.rows[(v&0xffffff)-1].Name) in ['AppendAllText','Copy']:
    nm=str(p.net.mdtables.MemberRef.rows[(v&0xffffff)-1].Name)
    if nm=='Copy':stack.pop();stack.pop();stack.pop()
    else:
     val=stack.pop();path=stack.pop()
     if fail_write:
      eh=next(e for e in b.exception_handlers if e.try_start<=pc-b.header_size<e.try_end);stack=['Injected log error'];nxt=b.header_size+eh.handler_start
     else:state[path]=state.get(path,'')+val
   elif v in [0x06000e7a,0x06000e8a,0x06000e5c]:stack.append(stack.pop()['reset'])
   elif v==0x0600500d:stack.pop();actions.append(('friend_data',{}))
   elif v==0x06007f37:stack.pop();stack.pop();stack.pop();actions.append(('friend',{}))
   elif v==0x0a000ae8:stack.append(len(stack.pop()))
   elif v==0x0a001367:idx=stack.pop();stack.append(stack.pop()[idx])
   elif v==0x06006084:stack.append(stack.pop().get('list',[]))
   elif v==0x06002456:
    row82=stack.pop();stack.append(row82.get('SendLikeState',row82.get('state',0)))
   elif v==0x06004ee3:stack.append(top if scene58 is None else scene58)
   elif v==0x060064d6:
    stack.pop()
    if fail_pump34:
     eh=next(e for e in b.exception_handlers if e.try_start<=pc-b.header_size<e.try_end);stack=['Injected pump failure'];nxt=b.header_size+eh.handler_start
    else:actions.append(('dispatch32_pump',{}))
   elif v==0x06004eee:
    cb=stack.pop();delay=stack.pop();actions.append(('deferred_pump34',dict(cb,delay=delay)));stack.append(1)
   elif v==0x06004edd:stack.append(top)
   elif v==0x06004e2a:state.setdefault('red_refresh_views',[]).append(stack.pop())
   elif v==0x0a000445:obj=stack.pop();stack.append(obj.get('name','MockWindow'))
   elif v==0x0a0000ba:stack.pop();state['closed_chain22']=True
   elif v==0x0600631c:stack.append(stack.pop()['reset'])
   elif v in [0x06005dd9,0x06006084]:stack.append(stack.pop()['list'])
   elif v in [0x0a0014f9,0x0a001685,0x0a0015ed]:stack.append(len(stack.pop()))
   elif v in [0x0a0014fa,0x0a001686,0x0a0015ee]:idx=stack.pop();stack.append(stack.pop()[idx])
   elif v in [0x0600223a,0x06000b6d,0x06000b77,0x06000b85]:stack.append(stack.pop()['id'])
   elif v in [0x06000971,0x0600096d,0x0600096f]:stack.append(stack.pop()[{0x06000971:'state',0x0600096d:'ad',0x0600096f:'items'}[v]])
   elif v in [0x06002223,0x06002221,0x0600221f,0x0600221b,0x06005ccb,0x06005cc7,0x06005ccf,0x06000b43,0x06000b3f]:stack.append(stack.pop()[{0x06002223:'left',0x06002221:'price',0x0600221f:'type',0x0600221b:'id',0x06005ccb:'id',0x06005cc7:'left',0x06005ccf:'max',0x06000b43:'state',0x06000b3f:'id'}[v]])
   elif v in [0x06002219,0x06002232,0x06000b6b,0x06000b75,0x06000b83,0x06002e0f,0x06002e11]:value=stack.pop();stack.pop()[v]=value
   elif v==0x06004e35:ident=stack.pop();stack.append((inventory or {}).get(ident,diamonds if ident==1001 else 0))
   elif v==0x060062e3:stack.pop();stack.append(stack.pop()['Way'])
   elif v==0x0a0015fe:key=stack.pop();stack.append(key in stack.pop())
   elif v==0x0a001135:key=stack.pop();stack.append(stack.pop()[key])
   elif v==0x0600612e:stack.append(stack.pop()['FriendList'])
   elif v==0x060062f4:stack.pop();stack.append(stack.pop().get('Unlocked',True))
   elif v==0x06004fe6:stack.append(stack.pop()['Seeds'])
   elif v==0x06004f77:stack.append(stack.pop()['Formula'])
   elif v==0x06006158:stack.append(stack.pop().get('MissEgg',False))
   elif v==0x06005f34:stack.append(stack.pop()['ShopItemList'])
   elif v in [0x06006dfb,0x06006df5]:
    assert stack.pop() is None and stack.pop() is None;obj=stack.pop();actions.append(('native_one_key' if v==0x06006dfb else 'native_confirm',{'self':obj}))
   elif v==0x06004e7e:
    kind=stack.pop();target=stack.pop();actions.append(('C2M_GetRivalBattleTeamInfoRequest_34118',{'PlayerId':target,'BattleType':kind}))
   elif v==0x06004f02:
    message=stack.pop();message['rpc42']=True;actions.append((next(str(t.TypeName) for t in p.net.mdtables.TypeDef.rows if any(m.row_index==(message['ctor']&0xffffff) for m in t.MethodList)),message));stack.append({'task42':True})
   elif v==manifest.get('rpc42',{}).get('coroutine'):assert stack.pop()['task42']
   elif v in [0x06004f00,0x06004f01]:
    notify41=stack.pop() if v==0x06004f01 else None
    message=stack.pop()
    if notify41 is not None:message['native_notification41']=notify41
    if fail_dispatch32 and message['ctor'] in [0x06002807,0x06002823,0x0600281e,0x0600280f,0x060027e6]:
     eh=next(e for e in b.exception_handlers if e.try_start<=pc-b.header_size<e.try_end);stack=['Injected dispatch send error'];nxt=b.header_size+eh.handler_start
    else:actions.append((REQ.get(message['ctor'],next((str(t.TypeName) for t in p.net.mdtables.TypeDef.rows if any(m.row_index==(message['ctor']&0xffffff) for m in t.MethodList)),hex(message['ctor']))),message))
   elif v==0x060051a1:stack.pop();stack.append(card)
   elif v==0x0600602c:item=stack.pop();stack.pop();stack.append(diamonds if item==1001 else tickets if item==40066 else 0)
   elif v==0x06005db9:
    ident=stack.pop();info=stack.pop()[0x4003af3];stack.append(next((t for t in (info or {}).get('TavernTaskList',[]) if t['Id']==ident),None))
   elif v==0x06005e78:stack.pop();stack.append(False)
   elif v in [0x060050da,0x060050dc,0x060050db,0x060051a8]:stack.pop();actions.append(({0x060050da:'afk',0x060050dc:'quick_ad',0x060050db:'quick_paid',0x060051a8:'god_battle'}[v],{}))
   elif v==0x06005105:kind=stack.pop();stack.pop();actions.append(('boss_battle',kind))
   elif v==0x0a0000ba:stack.pop()
   elif v in [0x06000e6a,0x06000e6e]:stack.append(stack.pop()['awards' if v==0x06000e6a else 'login'])
   else:
    table=v>>24;mr=(p.net.mdtables.MethodDef if table==6 else p.net.mdtables.MemberRef if table==10 else p.net.mdtables.MethodSpec).rows[(v&0xffffff)-1];name=str(mr.Method.row.Name if table==43 else mr.Name)
    if v==manifest.get('red87',{}).get('roots'):
     roots87=[]
     for view87 in list((ui83 or {}).values())+[scene58]:
      if not isinstance(view87,dict):continue
      roots87.extend(view87.get('children83',{}).values())
     stack.append(roots87)
    elif v==manifest.get('repairs83',{}).get('sweep_components'):
     inactive83=stack.pop();root83=stack.pop();assert inactive83
     def children83(node):return [node]+[z for c in node.get('nodes83',[]) for z in children83(c)]
     stack.append(children83(root83))
    elif v==manifest.get('repairs83',{}).get('ad_config'):stack.append(models.get('CommonADExchangeConfig',[]))
    elif v==manifest.get('repairs83',{}).get('ad_cast'):stack.append(iter(stack.pop()))
    elif v==manifest.get('repairs83',{}).get('ad_array'):stack.append(list(stack.pop()))
    elif v==manifest.get('refine71',{}).get('config_token'):stack.append(models.get('HeroAttributeTypeConfig',[{0x0400007b:1,0x0400007c:'攻击'},{0x0400007b:2,0x0400007c:'速度'},{0x0400007b:3,0x0400007c:'减伤'}]))
    elif v==manifest.get('refine71',{}).get('cast_token'):stack.append(iter(stack.pop()))
    elif v==manifest.get('refine71',{}).get('array_token'):stack.append(list(stack.pop()))
    elif v==0x2b000001:stack.append([])
    elif v==0x2b000100:
     ident71=stack.pop();stack.append(next((c for c in models.get('HeroAttributeTypeConfig',[{0x0400007b:1,0x0400007c:'攻击'},{0x0400007b:2,0x0400007c:'速度'},{0x0400007b:3,0x0400007c:'减伤'}]) if c[0x0400007b]==ident71),None))
    elif v==0x06004ded:stack.pop();stack.append(stack.pop())
    elif v==0x2b0000fe:stack.append(models.get('ResourceTipsListConfig',[]))
    elif v==0x2b0001d9:stack.append(iter(stack.pop()))
    elif v==manifest.get('collection69',{}).get('toarray_token'):stack.append(list(stack.pop()))
    elif name=='get_Values':obj=stack.pop();stack.append(list(obj.values()) if isinstance(obj,dict) else obj)
    elif v==0x2b000202:stack.pop();stack.pop();stack.pop();stack.append(models.get('SmithyForgeTypeConfig',{0x04000129:[],0x0400012a:[]}))
    elif name=='GetString':default=stack.pop();key=stack.pop();stack.append(state.get(key,default))
    elif name=='SetString':val=stack.pop();key=stack.pop();state[key]=val
    elif name=='Save':pass
    elif name=='Parse':stack.append(int(stack.pop()))
    elif v==0x2b00049b:ident=stack.pop();stack.append(models['DispatchTasksMainConfig'].get(ident))
    elif v==0x2b00049c:stack.pop();stack.append(models.get('DispatchTasksBaseConfig',{0x040002e8:720,0x040002e9:1,0x040002ea:10}))
    elif v==0x06004fa9:cfg=stack.pop();stack.pop();stack.append(cfg.get('heroes',[]))
    elif v in [0x06004fab,0x06004fac]:cfg=stack.pop();stack.pop();stack.pop();stack.append(cfg.get('condition',True))
    elif v==0x0a0006d8:import math;stack.append(math.ceil(stack.pop()))
    elif v==0x2b0004d4:stack.pop();stack.append({0x04000400:0})
    elif v==0x06005026:it=stack.pop();stack.pop();stack.append(all(a['Finished'] for a in it['AchieveList']))
    elif v in [0x2b000102,0x2b0000cb]:ident=stack.pop();ident=int(ident);stack.append({0x04000088:'孕育之种' if ident==902 else '特级种子'})
    elif v==0x06004dee:stack.append(stack.pop())
    elif v==0x2b000414:ident=stack.pop();stack.append({0x04000103:1 if ident=='1' else 2})
    elif v==0x06004f7b:
     packs=stack.pop();stack.pop();index=sum(i['State']==2 for i in packs or []);stack.append(packs[index] if packs and index<len(packs) else None)
    elif name=='get_Count':stack.append(len(stack.pop()))
    elif name=='ContainsKey':index=stack.pop();stack.append(index in stack.pop())
    elif name=='get_Item':index=stack.pop();stack.append(stack.pop()[index])
    elif name=='ToLowerInvariant':stack.append(stack.pop().lower())
    elif name=='Contains':word=stack.pop();stack.append(word in stack.pop())
    elif name in ['get_Param2','get_ClientTemplate','get_BuyTime','get_MaxBuyTime']:stack.append(stack.pop().get(name[4:],0))
    elif name=='get_ClickJumpType':stack.append(stack.pop().get('ClickJumpType',0))
    elif name.startswith('get_'):stack.append(stack.pop().get(name[4:],0) if name in ['get_RefreshLeftSec','get_NextRecoverLeftSec','get_PlantId','get_TotalSec','get_AdTask','get_TimeOutTimestamp'] else stack.pop()[name[4:]])
    elif name.startswith('set_'):value=stack.pop();stack.pop()[name[4:]]=value
    else:raise AssertionError((hex(rv),hex(pc),hex(v),name))
  elif n=='ceq':y=stack.pop();z=stack.pop();stack.append(z==y)
  elif n=='ret':
   if rv in [0x12f05c,0x7ccc8,0x7f6e4]:
    value=stack.pop();assert not stack;return actions+[('return',value)],state
   assert not stack;return actions,state
  elif n=='leave':
   regions72=[e for e in b.exception_handlers if e.exception_type==2 and e.try_start<=pc-b.header_size<e.try_end and not e.try_start<=v-b.header_size<e.try_end]
   regions72.sort(key=lambda e:e.try_end-e.try_start)
   if regions72:
    targets72=[b.header_size+e.handler_start for e in regions72]+[v];nxt=targets72[0];finally_targets72.extend(reversed(targets72[1:]))
   else:nxt=v
  elif n=='endfinally':nxt=finally_targets72.pop()
  elif n=='br':nxt=v
  elif n in ['brtrue','brfalse']:
   value=stack.pop();truth=value is not None and value is not False and value!=0
   if truth==(n=='brtrue'):nxt=v
  elif n in ['beq','bne.un','ble','blt','bge','bgt','ble.un','blt.un','bge.un','bgt.un']:
   y=stack.pop();z=stack.pop();op=n.split('.')[0];truth={'beq':lambda:z==y,'bne':lambda:z!=y,'ble':lambda:z<=y,'blt':lambda:z<y,'bge':lambda:z>=y,'bgt':lambda:z>y}[op]()
   if truth:nxt=v
  else:raise AssertionError((hex(rv),hex(pc),n))
  assert len(stack)<=b.max_stack,(hex(pc),len(stack),b.max_stack)
  pc=nxt
 raise AssertionError('loop')
def first(*args,**kw):return [x[0] for x in run(*args,**kw)[0]]

ON=262144
assert first(0)==[]
assert first(ON,ready=False)==[]
assert first(ON,store={})==['quick_data'],first(ON,store={})
assert first(ON,quick=1,price=50,diamonds=100)==['quick_paid']
assert first(ON,quick=1,price=50,diamonds=49)==[]
assert first(ON,quick=1,price=0,diamonds=0)==['quick_paid']
assert first(ON,ad=1)==['quick_ad']
assert first(ON,ad=1,card=False)==[]
for sec in [0,59,60,61,3600]:assert first(ON,seconds=sec)==(['afk'] if sec>60 else [])
for count in [9,10,11,52]:assert first(ON,seconds=61,count=count)==(['afk'] if count<10 else [])
s=dict(BASE);s[K('budget')]='10';assert first(ON,seconds=61,store=s)==['afk']
# Wrong hero initialization, modal/foreign screens, and General input locks must NOT block the background queue.
assert first(ON,seconds=61,locked=True,top={'type':1})==['afk']
assert first(ON,friends=[{'state':0}]*70+[{'state':1}])==['friend']
assert first(ON,friends=[{'state':2,'PlayerId':101}])==['C2M_ReceiveLikeRequest_35534']
s=dict(BASE);s[K('friend_check')]='0';assert first(ON,store=s)==['friend_data']
s=dict(BASE);s[K('afk_check')]='0';assert first(ON,store=s)==['afk_data']
s=dict(BASE);s.update({K('pending'):'afk',K('sent'):'1728000000',K('stage'):'领取中'})
a,ss=run(ON,store=s,seconds=61);assert a==[] and ss[K('stage')]=='领取中'
a,ss=run(ON,store=s,seconds=61,now=1728000016);assert a==[] and ss[K('pending')]==''
assert first(ON,store=ss,seconds=61,now=1728000017)==[]
assert first(ON,store=ss,seconds=61,now=1728000076)==['afk_data']
# Only a matching real response commits counts. Native login awards and unrelated responses don't count.
s=dict(BASE);s[K('pending')]='afk';assert run(ON,rv=0x64b60,store=s)[1][K('count')]=='1'
s=dict(BASE);s[K('pending')]='friend';assert run(ON,rv=0x64b60,store=s)[1][K('count')]=='0'
s=dict(BASE);s[K('pending')]='afk';assert run(ON,rv=0x64b60,store=s,login=True)[1][K('count')]=='0'
# Cross-day reset uses a fresh server countdown, and remains stable with +/- one-second rounding.
s=dict(BASE);s.update({K('day'):'479999',K('count'):'10',K('budget'):'10',K('pending'):'quick_data'})
_,s=run(ON,rv=0x64be0,store=s);assert s[K('count')]=='0' and s[K('budget')]=='0'
s[K('count')]='2';_,s=run(ON,rv=0x64be0,store=s,now=1728000001,reset_left=3599);assert s[K('count')]=='2'
print('Production v14 daily IL: single flag; paid/card quick claims; strict 60/61s; ten-claim daily limit; all friend rows; modal/hero gate regression; in-flight lock; timeout fresh queries; matching acknowledgements; stable server-day reset passed.')

s[K('count')]='3';_,s=run(ON,rv=0x64be0,store=s,now=1728000001,reset_left=3598);assert s[K('count')]=='3'

# Inject filesystem failure into the actual optional-write EH paths; task action and native prefix must still finish.
for k in [False,True]:
 a,state=run(ON,quick=1,price=50,full_prefix=True,fail_write=k)
 assert [v[0] for v in a]==['quick_paid']
 a,state=run(ON,seconds=61,full_prefix=True,fail_write=k)
 assert [v[0] for v in a]==['afk']
print('v15 optional-telemetry fault injection: failed status/entry writes do not cancel quick/normal AFK actions or block the native timer prefix.')
