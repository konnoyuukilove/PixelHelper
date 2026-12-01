import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'toolchain/python'))
from pathlib import Path
import struct,hashlib,ctypes,dnfile,json
from dncil.cil.body.reader import read_method_body_from_bytes
root=Path(__file__).resolve().parents[1]
original=(root/'build/original.dll').read_bytes();p=dnfile.dnPE(data=original);static=ctypes.CDLL(str(root/'build/xxtea.so'));static.decode.argtypes=static.encode.argtypes=[ctypes.c_void_p,ctypes.c_size_t,ctypes.c_void_p];initial_game_key61=ctypes.create_string_buffer(b'Carryu998877123'.ljust(16,b'\0'),16)
def op(o,t):return bytes([o])+struct.pack('<I',t)
def br(o,at,to):return bytes([o])+struct.pack('<i',to-at-5)
def body(rva,data=original):return read_method_body_from_bytes(data[p.get_offset_from_rva(rva):p.get_offset_from_rva(rva)+12000])
def code(rva,data=original):
 if data is not original:return template_code97(rva,data)
 b=body(rva,data);return data[p.get_offset_from_rva(rva)+b.header_size:p.get_offset_from_rva(rva)+b.header_size+b.code_size]
def tok_at(rva,offset):return struct.unpack_from('<I',original,p.get_offset_from_rva(rva)+offset+1)[0]
def patched(rva,edits):
 b=body(rva);c=bytearray(code(rva))
 for start,end,new in edits:
  assert len(new)<=end-start;c[start-b.header_size:end-b.header_size]=new+b'\0'*(end-start-len(new))
 return bytes(c)
# Original four validated static transformations are used only as templates.
enc=(root/'build/static_assets/variant3.bytes').read_bytes();buf=ctypes.create_string_buffer(enc,len(enc));static.decode(buf,len(enc)//4,initial_game_key61);template=buf.raw[:-4]

# Relocate the two retained presentation templates by semantic native identity.
TEMPLATE_RVA97={1560560: 1560512, 1634320: 1634272}
TEMPLATE_TOKEN97={67123719: 67123720, 67123978: 67123979, 67125344: 67125345, 67125347: 67125348, 67125348: 67125349, 67125426: 67125427, 67125429: 67125430, 67128617: 67128618, 67128618: 67128619, 67128619: 67128620, 67128621: 67128622, 67128622: 67128623, 67129463: 67129464, 67129464: 67129465, 67129465: 67129466, 67129466: 67129467}
def template_code97(rva,data):
 image=dnfile.dnPE(data=data);off=image.get_offset_from_rva(TEMPLATE_RVA97[rva]);b=read_method_body_from_bytes(data[off:off+12000]);result=bytearray(data[off+b.header_size:off+b.header_size+b.code_size])
 for i in b.instructions:
  if hasattr(i.operand,'value') and i.operand.value in TEMPLATE_TOKEN97:
   struct.pack_into('<I',result,i.offset-b.header_size+i.opcode.size,TEMPLATE_TOKEN97[i.operand.value])
 return bytes(result)

methods=[]
methods.append((0x18f010,2,code(0x18f010,template),0))
# Main-scene formation departure is presentation; retain the surrounding ready/response flow.
# Preserve every main-scene summon/departure callback. Accelerate the existing battle pipeline instead.
methods.append((0x7aecd,16,b'\x22'+struct.pack('<f',60.0)+b'\x2a',0))
# Tower-only entry acceleration; preserve all existing tween and Spine completion callbacks.
methods.append((0x7121d,64,code(0x7121d),0))
methods.append((0x83f4c,64,patched(0x83f4c,[(0x58,0x5d,b'\x22'+struct.pack('<f',0.01)),(0x82,0x87,b'\x22'+struct.pack('<f',0.01))]),0))
# These two wrappers only trace timings; their original logic is unchanged.
methods.append((0x45448,64,code(0x45448),0))
methods.append((0x81c04,64,code(0x81c04),0))
# Chest: accelerate the existing Spine timeline so its request event and completion both run.
boxprefix=b'\x02'+op(0x7b,0x40041c5)+op(0x6f,0x06000037)+b'\x22'+struct.pack('<f',1.0)+op(0x7d,0x0a001276)
methods.append((0x91b88,128,boxprefix+patched(0x91b88,[(0x2b,0x30,b'\x22'+struct.pack('<f',1.0)),(0x77,0x7c,b'\x22'+struct.pack('<f',1000.0))]),len(boxprefix)))
reset=b'\x02'+op(0x7b,0x4004e1a)+op(0x6f,0x06000037)+b'\x22'+struct.pack('<f',1.0)+op(0x7d,0x0a001276)
methods.append((0x182a7c,128,reset+code(0x182a7c),len(reset)))
# End chest score presentation through its native finalizer, restoring input and refreshing score.
methods.append((0x918bc,128,b'\x02'+op(0x28,0x06006525)+b'\x2a',0))
# Summon: use the existing skip path rather than removing server-result processing.
methods.append((0x14c9e8,256,patched(0x14c9e8,[(0x20,0x37,b'\x17')]),0))
methods.append((0x14c60c,256,patched(0x14c60c,[(0x6c,0x83,b'\x17'),(0x8c,0x91,b'\x17')]),0))
# Shared chest/summon results: fully bind every result synchronously, then close on the next timer tick.
methods.append((0x14ac74,128,patched(0x14ac74,[(0x19c,0x1d0,b'\x06'+op(0x28,0x6008659))]),0))
methods.append((0x14a994,128,patched(0x14a994,[(0xd,0x2c,b'\x17')]),0))
methods.append((0x14b0ce,128,b'\x02'+op(0x6f,0x0a0000ba)+b'\x2a',0))
# Auto features run from native page timers. All original timer work remains intact.
methods.append((0x14c0c0,1024,code(0x14c0c0),0))
# Tower failure closes only the tower defeat result, so the page can retry at its next scheduled tick.
lose=op(0x28,0x0a000653)+b'\x16'+op(0x7d,0x4003b0b);lose+=br(0x38,0x1fb+len(lose),0x2ce)
methods.append((0x18f50c,2048,patched(0x18f50c,[(0x1fb,0x250,lose)]),0))
on=tok_at(0x93174,0x5e)
# Keep ordinary failure completion, skip failure popup, keep main auto ON.
c=op(0x28,0x0a0000bb)+op(0x72,on)+op(0x7d,0x4003d39);c+=br(0x38,0x83+len(c),0x37e)
methods.append((0x1825cc,4,patched(0x1825cc,[(0x83,0xa2,c)]),0))
# Reenable at the next main scene timer tick, only if auto battle is available.
prefix=op(0x28,0x0a0000bb)+op(0x7b,0x4003d37);fix1=len(prefix);prefix+=b'\0'*5
prefix+=op(0x28,0x0a0000bb)+op(0x7b,0x4003d39)+op(0x72,on)+op(0x28,0x0a000085);fix2=len(prefix);prefix+=b'\0'*5
prefix+=op(0x28,0x0a0000bb)+op(0x72,on)+op(0x7d,0x4003d39)+b'\x02'+op(0x28,0x060064e2)
prefix=bytearray(prefix);prefix[fix1:fix1+5]=br(0x39,fix1,len(prefix));prefix[fix2:fix2+5]=br(0x3a,fix2,len(prefix));prefix=bytes(prefix)
methods.append((0x8f0fc,4,prefix+code(0x8f0fc),len(prefix)))
# Close the fully initialized reward window on the following timer tick.
suffix=b'\x20'+struct.pack('<i',809)+op(0x28,0x06004ef9)+b'\x17\x6a\x02\xfe\x06'+struct.pack('<I',0x0a0000ba)+op(0x73,0x0a0000ab)+op(0x28,0x06004eee)+b'\x26\x2a'
methods.append((0xea1cc,8,patched(0xea1cc,[(0xc,0x17,b''),(0x27c,0x2a8,suffix)]),0))
# Relocate metadata with an extended #US stream; all existing tokens retain identity.
metaoff=p.get_offset_from_rva(p.net.struct.MetaDataRva);meta=bytearray(original[metaoff:metaoff+p.net.struct.MetaDataSize]);us=p.net.metadata.streams[b'#US'];usbytes=bytearray(meta[us.struct.Offset:us.struct.Offset+us.struct.Size]);paths={}
def compressed(n):
 if n<128:return bytes([n])
 if n<16384:return bytes([(n>>8)|128,n&255])
 return bytes([(n>>24)|192,(n>>16)&255,(n>>8)&255,n&255])
for bit in [1,2,4,8,16,32,64,128,256,512,513,1024,1025,2048,4096,4097,8192,16384,32768,65536,131072,131073,262144,262145,524288,1048576,2097152,2097153,4194304,4194305,8388608]:
 s='/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/feature'+str(bit);blob=s.encode('utf-16le')+b'\0';paths[bit]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
reserve_paths={}
for n in range(31):
 blob=('/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/reserve'+str(n)).encode('utf-16le')+b'\0';reserve_paths[n]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
blob=b''.join([])
value='/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/reserve-updating';blob=value.encode('utf-16le')+b'\0';reserve_updating=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
logs={}
for name in ['DIRECT_POLL','DIRECT_LOCKED','DIRECT_BACKGROUND','DIRECT_BUSY','DIRECT_REQUEST','MAIN_START_NATIVE','MAIN_END_NATIVE','TOWER_INTENT','TOWER_INIT','TOWER_START','AUTO_BOX','AUTO_SUMMON','AUTO_TOWER','DISPATCH_REFRESH','DISPATCH_FOUND','RUNTIME12_LOADED','BOX_POLL','BOX_POPUP','BOX_PENDING','BOX_INACTIVE','BOX_INPUT_LOCK','BOX_SCORE_BUSY','SUMMON_POLL','SUMMON_TEN_READY','ARENA_START','DAILY14_TICK','DAILY14_REQUEST','DAILY14_ACK']:
 blob=(('[EGH14] ' if name.startswith('DAILY14') else '[EGH12] ' if name.startswith(('RUNTIME12','BOX_','SUMMON_','ARENA_')) else '[EGH08] ' if name.startswith('DISPATCH_') else '[EGH07] ' if name.startswith('AUTO_') else ('[EGH06] ' if name.startswith('TOWER_') else '[EGH05] '))+name).encode('utf-16le')+b'\0';logs[name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
extra_strings={}
for name,value in [('dispatch_latch','egskip_dispatch_scroll_stop_v08'),('yes','1'),('alternate','2'),('empty',''),('operation_epoch','egskip_dispatch_operation_epoch_v10'),('operation_id','egskip_dispatch_operation_task_v10'),('operation_kind','egskip_dispatch_operation_kind_v10'),('opening','open'),('request','request'),('dispatching','dispatching'),('quota_wait','quota_wait'),('quota_before','egskip_dispatch_quota_before_v12'),('box_pending','egskip_box_pending_v11'),('summon_pending','egskip_summon_pending_v11')]:
 blob=value.encode('utf-16le')+b'\0';extra_strings[name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob

# One daily control with persistent status written by the actual game process.
for name,value in [('epoch','egskip_daily14_epoch'),('pending','egskip_daily14_pending'),('sent','egskip_daily14_sent'),('quick_check','egskip_daily14_quick_check'),('afk_check','egskip_daily14_afk_check'),('friend_check','egskip_daily14_friend_check'),('count','egskip_daily14_afk_count'),('budget','egskip_daily14_afk_budget'),('day','egskip_daily14_day'),('stage','egskip_daily14_stage'),('zero','0'),('empty',''),('quick_data','quick_data'),('quick_paid','quick_paid'),('quick_ad','quick_ad'),('afk_data','afk_data'),('afk','afk'),('friend_data','friend_data'),('friend','friend'),('hook_path','/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/daily-hook.txt'),('hook_on','EGH25: 持续模式主场景定时器已进入，游戏可见日常开关=ON'),('hook_off','EGH25: 持续模式主场景定时器已进入，游戏可见日常开关=OFF'),('status_path','/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/daily-status.txt'),('suffix',' 次（含旧版记录）；自动上限10次；心跳 '),('count_prefix','；普通挂机已记 '),('ready','日常自动：持续检测中'),('loading','日常自动：等待游戏主界面'),('idle','日常自动：等待挂机时间、次数或好友奖励'),('timeout','日常自动：请求超时，重新查询后继续'),('quick_data_status','日常自动：查询快速挂机次数'),('quick_paid_status','日常自动：领取快速挂机（按游戏原价扣钻）'),('quick_ad_status','日常自动：领取免广告快速挂机'),('afk_data_status','日常自动：查询普通挂机时间'),('afk_status','日常自动：领取普通挂机'),('friend_data_status','日常自动：查询好友奖励'),('friend_status','日常自动：领取并赠送好友奖励'),('error',' [EGH14] 日常执行异常')]:
 blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
for name,value in [('phase', 'egskip_daily16_phase'), ('recover', 'egskip_daily16_recover'), ('expect_id', 'egskip_daily16_expect_id'), ('expect_group', 'egskip_daily16_expect_group'), ('expect_type', 'egskip_daily16_expect_type'), ('category', 'egskip_daily16_category'), ('pass_index', 'egskip_daily16_pass_index'), ('common_index', 'egskip_daily16_common_index'), ('entry_index', 'egskip_daily16_entry_index'), ('module_index', 'egskip_daily16_module_index'), ('sea_id', 'egskip_daily16_sea_id'), ('cycle_at', 'egskip_daily16_cycle_at'), ('loaded_common', 'egskip_daily16_loaded_common'), ('month_data', 'month_data'), ('month', 'month'), ('task_data', 'task_data'), ('task_daily', 'task_daily'), ('task_week', 'task_week'), ('task_main', 'task_main'), ('shop_data', 'shop_data'), ('shop_diamond', 'shop_diamond'), ('shop_gift', 'shop_gift'), ('shop_special', 'shop_special'), ('shop_supply', 'shop_supply'), ('pass_open', 'pass_open'), ('pass_data', 'pass_data'), ('pass_task', 'pass_task'), ('pass_reward', 'pass_reward'), ('common_list', 'common_list'), ('common_data', 'common_data'), ('common_reward', 'common_reward'), ('arena_data', 'arena_data'), ('arena_reward', 'arena_reward'), ('activity_list', 'activity_list'), ('sea_data', 'sea_data'), ('sea', 'sea'), ('sea_box', 'sea_box'), ('chain_data', 'chain_data'), ('chain', 'chain'), ('month_data_status', '日常自动：查询月签到'), ('month_status', '日常自动：领取月签到'), ('task_data_status', '日常自动：查询任务奖励'), ('task_daily_status', '日常自动：领取日常任务'), ('task_week_status', '日常自动：领取周常任务'), ('task_main_status', '日常自动：领取主线任务'), ('shop_data_status', '日常自动：查询商城免费奖励'), ('shop_diamond_status', '日常自动：领取免广告钻石'), ('shop_gift_status', '日常自动：领取商城免费礼包'), ('shop_special_status', '日常自动：领取每日特惠免费礼包'), ('shop_supply_status', '日常自动：一键领取每日补给'), ('pass_open_status', '日常自动：查询通行证列表'), ('pass_data_status', '日常自动：查询通行证奖励'), ('pass_task_status', '日常自动：领取通行证任务'), ('pass_reward_status', '日常自动：领取通行证等级奖励'), ('common_list_status', '日常自动：查询其他通行证列表'), ('common_data_status', '日常自动：查询其他通行证奖励'), ('common_reward_status', '日常自动：领取其他通行证奖励'), ('arena_data_status', '日常自动：查询竞技场通行证'), ('arena_reward_status', '日常自动：领取竞技场通行证奖励'), ('activity_list_status', '日常自动：查询活动列表'), ('sea_data_status', '日常自动：查询秘海寻宝次数'), ('sea_status', '日常自动：自动探寻宝藏'), ('sea_box_status', '日常自动：领取航行累计奖励'), ('chain_data_status', '日常自动：查询活动免费礼包'), ('chain_status', '日常自动：领取活动免费礼包'), ('sail', 'sail'), ('Sail', 'Sail'), ('sea_title', '秘海寻宝'), ('chain_lower', 'chain'), ('chain_upper', 'Chain'), ('pack_title', '限定礼包')]:
 blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob

# v17 worker keys are separate from the existing reward sweep state.
WORK17_KEYS='farm_batch worker_at worker_phase known_sea sea_left sea_box_count sea_box_max sea_until sea_ready chain_ready farm_ready farm_id growth_left cat_ready cat_formula town_ready town_type town_expect town_buy_id'.split()
WORK17_KINDS={'farm_data':'查询庄园','farm_change':'采摘、收获、补种或施肥','farm_pick':'采摘成熟作物','farm_harvest':'收获作物','cat_data':'查询或开始猫灵契约','cat_reward':'领取契约猫灵','town_data':'查询庄园或排位商店','town_buy':'购买免费、金币商品或每日种子'}
for name,value in [('preg_seed_name','孕育之种')]+[(k,'egskip_daily17_'+k) for k in WORK17_KEYS]+[(k,k) for k in WORK17_KINDS]+[(k+'_status','日常自动：'+v) for k,v in WORK17_KINDS.items()]:
 blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob

# v18: separate owned-response flags and an event-driven continuation.
WORK18_KEYS='god_count god_ad_attempt god_rank_done reply_candidate reply_bg fast_only service_turn adventure_phase adventure_at trial_type world_ready god_ready brave_ready brave_id brave_index brave_best summon_ready summon_count summon_day summon_attempt summon_kind fertilizer_ready fertilizer_ad fertilizer_left fertilizer_cd tower_ad tower_left ads_id ads_left ads_ready'.split()
WORK18_KINDS={'daily_data':'查询每日冒险次数','daily_sweep':'领取每日冒险奖励','advert':'领取已有免广告权益奖励','world_data':'查询异界入侵','world_fight':'挑战异界入侵','world_sweep':'扫荡异界入侵剩余次数','god_data':'查询诸神试炼','god_fight':'挑战诸神试炼','god_rank':'领取诸神试炼排行每日奖励','god_ad':'查询诸神试炼广告次数','brave_data':'查询勇者秘境三星难度','brave_sweep':'扫荡最高三星勇者秘境','summon_data':'查询每日召唤','summon_daily':'完成每日两次单抽','fertilizer_data':'查询免费肥料广告','tower_data':'查询属性塔免广告次数'}
for name,value in [(k,'egskip_daily18_'+k) for k in WORK18_KEYS]+[(k,k) for k in WORK18_KINDS]+[(k+'_status','日常自动：'+v) for k,v in WORK18_KINDS.items()]:
 blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob

# Scoped, read-only mine request/response diagnostics.
for name,value in [('audit_origin85', 'egskip85_mine_origin'), ('audit_packet85', 'egskip85_mine_packet'), ('audit_auto85', '自动'), ('audit_manual85', '手动'), ('audit_req85', '抢矿实际提交前：'), ('audit_reply85', '抢矿原始回包：'), ('audit_rpc85', '；RpcId='), ('audit_target85', '；目标='), ('audit_occupier85', '；占领者='), ('audit_leader85', '；队长技能='), ('audit_mode85', '；发送入口='), ('audit_raw85', 'Send(message)'), ('audit_notify85', 'Send(message,37308)'), ('audit_success85', '；Success='), ('audit_slots85', '；回包列表数='), ('audit_sep85', ','), ('audit_null85', '；阵容=null'), ('audit_T0_85', '；T0[Id,Pos,Tier,Skin,Power,Awaken]='), ('audit_T1_85', '；T1[Id,Pos,Tier,Skin,Power,Awaken]='), ('audit_T2_85', '；T2[Id,Pos,Tier,Skin,Power,Awaken]='), ('audit_T3_85', '；T3[Id,Pos,Tier,Skin,Power,Awaken]='), ('audit_T4_85', '；T4[Id,Pos,Tier,Skin,Power,Awaken]='), ('audit_T5_85', '；T5[Id,Pos,Tier,Skin,Power,Awaken]='), ('audit_P0_85', '；P0[Id,Pos,Tier,Skin,Power,Awaken]='), ('audit_P1_85', '；P1[Id,Pos,Tier,Skin,Power,Awaken]='), ('audit_P2_85', '；P2[Id,Pos,Tier,Skin,Power,Awaken]='), ('audit_P3_85', '；P3[Id,Pos,Tier,Skin,Power,Awaken]='), ('audit_P4_85', '；P4[Id,Pos,Tier,Skin,Power,Awaken]='), ('audit_P5_85', '；P5[Id,Pos,Tier,Skin,Power,Awaken]=')]:
 blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
for name,value in [('mine_power86', 'mine_power86'), ('mine_power86_status', '日常自动：后台刷新抢矿英雄战力'), ('mine_animals86', 'mine_animals86'), ('mine_animals86_status', '日常自动：后台刷新抢矿幻灵阵容'), ('mine_power_ready86', 'egskip86_power_ready'), ('mine_animals_ready86', 'egskip86_animals_ready'), ('mine_power_owner86', 'egskip86_power_owner'), ('mine_animals_owner86', 'egskip86_animals_owner'), ('mine_blocked86', 'egskip86_blocked_heroes'), ('mine_comma86', ','), ('mine_refresh86', '抢矿阵容已按原生回包刷新；排除已出战英雄后自动上阵'), ('mine_sync86', '矿位回包已同步；取消旧的抢矿准备并复查自身矿位')]:
 blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
# v19 state and presentation filters.
for name,value in [('mine_pass84','egskip84_mine_pass'),('mine_seen84','egskip84_mine_seen_'),('mine_submit84','后台抢矿提交核对（目标/本轮/已占位置/能量消耗）：')]:
 blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
WORK19_KEYS='extra_phase farm19_ready farm_ad_id farm_gift_id farm_gift_ready forge_ready mine_ready mine_slots mine_offset mine_target mine_detail_ready mine_retry_at mine_sent_at mine_sent_target access_ready main_request main_request_at main_recovered'.split()
WORK19_KINDS={'farm19_data':'查询庄园建筑加速','farm_ad':'领取建筑广告加速','farm_gifts':'查询庄园免费礼包','farm_gift':'领取庄园免费礼包','forge_data':'查询锻造材料','forge':'自动锻造','mine_self':'查询抢矿空位','mine_friends':'查询好友末尾矿场','mine_detail':'查询好友矿场','mine_snatch':'抢好友矿场','access_data':'查询诸神广告凭证','access_claim':'领取诸神广告凭证'}
for name,value in [(k,'egskip_daily19_'+k) for k in WORK19_KEYS]+[(k,k) for k in WORK19_KINDS]+[(k+'_status','日常自动：'+v) for k,v in WORK19_KINDS.items()]+[('red_'+str(j),v) for j,v in enumerate(['Recharge','recharge','Pay','pay','Gift','Pack','Shop','Foundation','FirstCharge','MonthCard','Specials','Charge','purchase','Buy','Btn_buy'])]:
 blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
WORK20_KEYS='init20 farm20_at farm20_due farm20_due_id coin20_at coin20_phase log_req log_ack log_error log_count log_pending last_action'.split()
WORK20_WORDS={'coin20_data':'查询金币兑换档','coin20_claim':'兑换金币','log_path':'/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/actions.log','log_prev':'/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/actions.previous.log','log_req_text':'|请求|','log_ack_text':'|回包|','log_error_text':'|超时|','newline':'\n'}
for name,value in [(k,'egskip_daily20_'+k) for k in WORK20_KEYS]+[(k,k if k in {'coin20_data','coin20_claim'} else v) for k,v in WORK20_WORDS.items()]+[(k+'_status','日常自动：'+v) for k,v in WORK20_WORDS.items() if k.startswith('coin20_')]:
 blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
for name in ['manual_activity_id','manual_activity_at','main_flight','presentation22_at','presentation22_mask']:
 blob=('egskip_daily21_'+name).encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
for name,value in [('red_main22','Main'),('chain_close22','|处理|关闭自动限定礼包页面'),('main_send21','|请求|主线挑战'),('main_ack21','|回包|主线挑战'),('main_timeout21','|超时|主线挑战，重新尝试'),('main_recover21','|恢复|主线已结束但未结算，补原生结算')]:
 blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
for name,value in [('mine_backoff24','egskip_mine24_retry_'),('mine_reply24','|核对|抢矿37308；请求目标='),('mine_reply_id24','；回包目标='),('mine_reply_result24','；原生Success值='),('mine_timeout24','|暂停|抢矿未确认，先复查自身矿位；目标冷却300秒，其他日常继续')]:
 blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
for name,value in [('action_AUTO_BOX','|执行|自动开箱'),('action_AUTO_SUMMON','|执行|自动召唤'),('action_AUTO_TOWER','|执行|自动爬塔'),('action_DISPATCH_REFRESH','|执行|刷新派遣（耗钻）')]+[(k,'egskip_daily23_'+k) for k in ['dispatch_at','dispatch_manual']]+[(k,k) for k in ['dispatch_data','dispatch_send','dispatch_refresh','dispatch_claim','dispatch_speed']]+[(k+'_status','日常自动：'+v) for k,v in {'dispatch_data':'查询派遣','dispatch_send':'派出卷轴任务','dispatch_refresh':'刷新派遣（耗钻）','dispatch_claim':'领取完成派遣','dispatch_speed':'加速派遣（耗钻）'}.items()]:
 blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
for name,value in [(k,'egskip_activity25_'+k) for k in ['activity_sending25','activity_entry25','activity_due25']]+[('activity_owner_list25','egskip_activity25_list_'),('activity_owner_detail25','egskip_activity25_detail_'),('one25','1'),('voyage25','oyage'),('chainpack25','ChainPack'),('chainpack_lower25','chain_pack'),('chainpack_flat25','chainpack')]:
 blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
for name,value in [(k,'egskip_daily26_'+k) for k in ['mine_ad_ready26','mine_ad_item26','mine_ad_seen26','mine_ad_due26_20','mine_ad_due26_22','tower_ready26','coin_due26','tower_owner26','mine_ad_buy26','afk_retry26','afk_need26']]+[(k,k) for k in ['mine_ad_data26','mine_ad_claim26','tower_ad_claim26']]+[(k+'_status','日常自动：'+v) for k,v in {'mine_ad_data26':'查询挖矿免广告剩余次数','mine_ad_claim26':'领取挖矿免广告资源','tower_ad_claim26':'领取属性塔免广告次数'}.items()]:
 blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
# v27: bounded overlapping lanes, quiet ownership, guild and mature cave rewards.
WORK27_KEYS='auto27 cat_owner27 god_owner27 cat_due27 guild_at27 guild_ready27 guild_due27 guild_day27 mine_due27 resume27 act_ready27 act_task27 act_box_id27 act_kind27 act_last27 act_last_at27'.split()
WORK27_CONTEXT='pending sent recover expect_id expect_group expect_type last_action'.split()
WORK27_KEYS += [lane+'_'+key for lane in ['park27','resume27'] for key in WORK27_CONTEXT]
WORK27_KINDS={'mine_collect27':'领取到期矿洞（逐个矿位）','guild_data27':'查询公会砍价状态','guild_bargain27':'公会砍价','guild_buy55':'购买负钻砍价商品','guild_sign27':'公会签到','act_data27':'查询活动任务奖励','act_chain27':'查询赏金任务和积分箱','act_claim27':'领取活动已完成任务','act_chain_claim27':'领取赏金任务奖励','act_box27':'领取活动积分箱'}
for name,value in [(k,'egskip_daily27_'+k) for k in WORK27_KEYS]+[(k,k) for k in WORK27_KINDS]+[(k+'_status','日常自动：'+v) for k,v in WORK27_KINDS.items()]:
 blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
for name in 'guild_schema55 guild_buy_day55 guild_buy_price55 guild_bought_day55'.split():
 blob=('egskip55_'+name).encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
for name,value in [('guild_buy_detail55','负钻购买核对（商品日期/签名现价）：'),('act_chain_word27','ChainTask'),('act_chain_lower27','chain_task'),('act_chain_title27','赏金任务'),('act_task_word27','ActivityTask'),('act_task_common27','CommonActivityTask')]:
 blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
WORK28_KEYS='poll29_month_data poll29_task_data poll29_shop_data poll29_pass_open poll29_common_list poll29_arena_data poll29_world_data poll29_god_data poll29_summon_data poll29_tower_data mine_owner28 god_due28 diag28_at why_god28 why_mine28 why_activity28 why_way28'.split()
for name,value in [(k,'egskip_daily28_'+k) for k in WORK28_KEYS]+[('diag28_path','/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/runtime-state.txt')]+[('diag28_'+k,k+'=') for k in ['time','phase','pending','park','adventure','worker','mine_slots','mine_offset','god','mine','activity','way','daily','batch','dispatch_pending','dispatch_sent']]+[('diag28_sep',' ; '),('activity_probe28','活动检查（编号/预制名/标题/模板/跳转类型）：'),('mine_probe28','矿位核对：'),('god_probe28','诸神检查（状态/服务端已挑战/凭证库存/去广告权益）：'),('way_probe28','免广告途径（先资源ID，再各途径类型/已领/上限/冷却）：')]:
 blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
FEATURE_NAMES30='month shop world god summon tower mine_tools mine_energy pass common arena tasks catalog guild_sign guild_bargain quick friend farm_gifts town4 town5 fertilizer_ads phantom phantom_free'.split()
KEYS30='reset30 active30 lane30 focus_until30 why_daily30 god_before30 dispatch_due30 catalog_wait30 act_wait30 role30 god_bonus30 god_bonus_before30 god_bonus_reset30 access_buy30'.split()
KEYS30 += [prefix+feature for feature in FEATURE_NAMES30 for prefix in ['done30_','retry30_','seen30_','seen_reset30_','waiting30_']]
for name,value in [(k,'egskip_daily30_'+k) for k in KEYS30]+[(k,k) for k in FEATURE_NAMES30]+[('activity_done30','egskip82_activity_done_'),('activity_seen30','egskip_daily30_activity_seen_'),('activity_seen_reset30','egskip_daily30_activity_seen_reset_'),('daily_complete30','每日完成：'),('daily_until30','；下次刷新=')]:
 if 'd14_'+name in extra_strings:continue
 blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
LABELS30={'phantom_free':'幻灵每日免费单抽','fertilizer_ads':'免费肥料次数','month':'月签到','shop':'商城免费奖励','world':'异界入侵','god':'诸神试炼','summon':'每日单抽','tower':'属性塔免广告次数','mine_tools':'矿井免广告次数','mine_energy':'矿洞精力免广告次数','pass':'通行证任务和奖励','common':'其他通行证奖励','arena':'竞技场通行证奖励','tasks':'任务奖励','catalog':'活动奖励','guild_sign':'公会签到','guild_bargain':'公会砍价','quick':'快速挂机次数','friend':'好友奖励','farm_gifts':'庄园免费礼包','town4':'庄园商店','town5':'排位种子商店'}
for name,value in [('label30_'+k,v) for k,v in LABELS30.items()]+[('log_complete30','|完成|'),('log_wait30','|等待|'),('daily_wait30','未确认清空；稍后按状态继续：')]:
 blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
KEYS31='phantom_phase31 phantom_ready31 phantom_left31 phantom_cd31 phantom_type31 phantom_single_id31 phantom_single_price31 phantom_ten_id31 phantom_ten_price31 phantom_before31 phantom_qty31 phantom_paid31 phantom_free_used31 phantom_day31 phantom_owner31 phantom_last_draw31'.split()
for name,value in [(k,'egskip_daily31_'+k) for k in KEYS31]+[('phantom_data31','phantom_data31'),('phantom_draw31','phantom_draw31'),('phantom_data31_status','日常自动：查询幻灵每日钻石召唤次数'),('phantom_draw31_status','日常自动：幻灵召唤（按服务器钻石/免费报价）'),('label30_phantom','幻灵每日钻石召唤'),('phantom_quote_wait31','幻灵召唤等待：钻石余额不足或当前没有可用钻石报价；未按召唤券报价执行'),('phantom_clock_wait31','幻灵召唤等待：尚未确认服务器每日刷新时钟'),('phantom_state31','幻灵召唤核对：剩余钻石次数=')]:
 blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
KEYS32=['dispatch32_pending', 'dispatch32_sent', 'dispatch32_recover', 'dispatch32_expect_id', 'dispatch32_expect_group', 'dispatch32_expect_type', 'dispatch32_last_action', 'dispatch32_saved_pending', 'dispatch32_saved_sent', 'dispatch32_saved_recover', 'dispatch32_saved_expect_id', 'dispatch32_saved_expect_group', 'dispatch32_saved_expect_type', 'dispatch32_saved_last_action', 'dispatch32_ack', 'dispatch32_quota_before', 'dispatch32_enabled', 'dispatch32_running']
for name in KEYS32:
 blob=('egskip_daily32_'+name).encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
KEYS34='pump_pending34 pump_at34 activity_manual_until34 mine_hold34 phantom_free_due34'.split()
for name,value in [(k,'egskip_daily34_'+k) for k in KEYS34]+[('activity_ui34','activity'),('chain_ui34','chainpack'),('mine_scan34','好友矿场返回条数（从末尾检查）：'),('mine_wait34','抢矿等待当前主线战斗结束；随后读取新详情'),('pump_error34',' [EGH34] deferred pump error')]:
 blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
KEYS36=['mine_scan_until36']
for name,value in [(k,'egskip_daily36_'+k) for k in KEYS36]+[('mine_skip36','矿洞筛选：无可抢目标或扫描结束；空位稍后再查'),('mine_energy36','抢矿暂停：精力不足'),('mine_team36','抢矿暂停：原生挑战阵容未准备'),('mine_occupied36','抢矿跳过：目标已被占领'),('mine_row36','好友矿筛选（编号/矿种/占领/保护/锁定）：')]:
 raw=value.encode('utf-16le')+b'\0';idx=len(usbytes);usbytes+=compressed(len(raw))+raw;extra_strings['d14_'+name]=0x70000000+idx
for name,value in [('mine_ui43', 'egskip_mine43_ui'), ('mine_open43', '抢矿需手动打开布阵，后台不弹页；其他日常继续；目标='), ('mine_auto43', '抢矿：执行原版一键上阵'), ('mine_start43', '抢矿：执行原版确认，等待占领结果'), ('mine_stage43', 'ui'), ('mine_native_sent43', 'sent'), ('diag28_mine_ui43', 'mine_ui=')]:
 blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
for name,value in [('mine_team78','mine_team78'),('mine_team78_status','日常自动：后台查询好友抢矿阵容'),('mine_team_target78','egskip78_mine_team_target78'),('mine_team_ready78','egskip78_mine_team_ready78'),('mine_team_owner78','egskip78_mine_team_owner78')]:
 blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
for name,value in [('rpc_state42', 'egskip_mine42_state'), ('rpc_info42', 'egskip_mine42_info'), ('rpc_wait42', 'waiting'), ('rpc_result42','result'), ('rpc_ack42', 'ack'), ('rpc_error42', 'error'), ('rpc_sent42', '抢矿RPC已提交（占领仍等待37308）；目标='), ('rpc_ack_text42', '抢矿RPC接收回执；目标='), ('rpc_error_text42', '抢矿RPC异常；目标='), ('rpc_empty42', '空RPC回执'), ('rpc_id42', '；RPC编号='), ('rpc_body42', '；内容='), ('diag28_rpc42', 'rpc42='), ('diag28_rpc_detail42', 'rpc_detail42='), ('diag28_sent','sent='), ('diag28_park_sent','park_sent='), ('diag28_mine_retry','mine_retry='), ('diag28_mine_due','mine_due=')]:
 blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
for name,value in [('mine_handed41','egskip_mine41_handed'),('mine_send41','抢矿已交给原生带回包通知的发送入口（非占领确认）；目标='),('mine_feedback41','抢矿等待期间游戏提示（同期信息，尚未确认归属）：'),('mine_report41','抢矿等待期间错误报告（代码/内容）：')]:
 blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
for name,value in [('mine_wait40','矿洞等待既定复查/重试时间（到期自动继续，不延后）：')]:
 blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
for name,value in [('arena_stamp39','egskip_arena39_stamp'),('arena_queue39','竞技场：布阵初始化完成，延后确认'),('arena_submit39','竞技场：提交当前阵容'),('arena_adjust39','竞技场：确认原生多队阵容'),('arena_duplicate39','竞技场：已提交，忽略重复确认')]:
 blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
for name,value in [('mine_team38','抢矿阵容已准备（复制当前布阵，缺位时一键上阵）；人数='),('mine_team_count38','egskip_daily38_mine_team_count38')]:
 blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob

# v43: shop scheduling keys are isolated from older all-day completion records.
value='egskip_daily43_why_shop';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_why_shop45']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='egskip_daily43_shop_due';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_shop_due45']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='商店核对：';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_shop_check45']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='商店数据过期或类型不匹配；重新查询，不记完成';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_shop_wait45']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='商店扫描结束；按实际刷新时间复查';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_shop_scan45']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='商店余额不足，稍后重查；商品=';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_shop_money45']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='购买商品；商店/商品/数量=';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_shop_send45']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='|处理|自动关闭诸神试炼伤害结算页';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_shop_close45']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='egskip_daily48_done30_town4';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_done30_town4']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='egskip_daily48_done30_town5';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_done30_town5']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob


# v44: bounded manor fairness and durable exception diagnostics.
value='egskip_daily44_manor_check';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_manor_check46']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='egskip_daily44_last_error';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_last_error46']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='egskip_daily44_why_farm';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_why_farm46']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='庄园调度：查询后优先续接施肥/收种';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_farm_query46']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='庄园快照过期，重查后继续，不跳过本批次';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_farm_stale46']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='庄园施肥（地块/肥料/数量/剩余秒）=';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_farm_action46']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='庄园生长检查（地块/剩余秒/小肥库存/大肥库存）=';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_farm_skip46']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='日常调度异常（已保存，稍后继续）：';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_scheduler_error46']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='manor_phase=';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_diag28_manor_phase']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='service_turn=';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_diag28_service_turn']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='farm=';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_diag28_farm']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='shop=';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_diag28_shop']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='last_error=';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_diag28_last_error']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob


value='egskip_daily44_serial_family';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_serial_family47']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='egskip_daily44_serial_lane';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_serial_lane47']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='egskip_daily44_serial_started';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_serial_started47']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='egskip_daily44_serial_note';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_serial_note47']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='任务批次开始：';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_serial_begin47']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='任务批次收尾/等待到期：';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_serial_end47']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='任务批次超时，保留未完成状态并退出本批：';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_serial_timeout47']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='egskip_daily44_brave_due';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_brave_due47']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='egskip89_trial_due_1';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_trial_due47_1']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='egskip89_trial_due_2';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_trial_due47_2']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='egskip89_trial_due_3';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_trial_due47_3']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='egskip89_trial_due_4';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_trial_due47_4']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob

value='egskip_ore45_ore_wait48';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_ore_wait48']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='egskip_ore45_ore_ack48';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_ore_ack48']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='egskip_ore45_ore_grid48';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_ore_grid48']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='egskip_ore45_ore_index48';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_ore_index48']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='egskip_ore45_ore_sent48';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_ore_sent48']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='egskip_ore45_ore_halt48';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_ore_halt48']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='egskip_ore45_ore_epoch48';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_ore_epoch48']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='egskip_ore45_ore_status48';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_ore_status48']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='egskip_ore45_ore_next48';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_ore_next48']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='ore_pick48';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_ore_pick48']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='矿井自动：发送采矿操作；格子=';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_ore_send48']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='矿井自动：收到对应采矿回包';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_ore_reply48']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='矿井自动：采矿回包超时，已暂停；对应回包或手动采矿成功后自动继续；勿重复连点';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_ore_timeout48']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='矿井自动：镐子不足，等待恢复';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_ore_empty48']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='矿井自动：存在未收集的宠物蛋，暂停向下挖掘';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_ore_egg48']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
value='矿井自动：暂无可挖格子，等待地图更新';blob=value.encode('utf-16le')+b'\0';extra_strings['d14_ore_none48']=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob

# 0.62 execution feedback; unique names keep crypto buffers isolated.
for feedback_name62,feedback_value62 in {'ore_publish_at103':'egskip_ore_publish_at103', 'ore_feedback_path62': '/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/mine-execution62.txt', 'ore_feedback62': 'egskip_ore62_feedback', 'ore_feedback_at62': 'egskip_ore62_feedback_at', 'ore_mask_name62': 'Btn_listMask', 'ore_pause_path62':'/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/mine-paused62','ore_gold75':'发现金蛋，已暂停全部自动采矿；请手动处理，处理后自动继续','ore_paused62':'录制与复刻已暂停，已有记录保留', 'ore_ready62': '矿图已连接，等待有效动作计划', 'ore_wait62': '采矿请求已发送，等待对应回包', 'ore_no_page62': '等待打开矿井页面', 'ore_daily62': '矿图已连接，等待当前日常任务收尾', 'ore_animation62': '等待矿井动画结束', 'ore_mask62': '等待游戏解除矿井操作遮罩', 'ore_init62': '等待矿井控件初始化', 'ore_touch62': '等待手动按压结束', 'ore_record62': '正在手动记录，自动采矿暂停', 'ore_pick_sent62': '镐子操作已发送，等待回包', 'ore_bomb_sent62': '炸药操作已发送，等待回包', 'ore_drill_sent62': '地钻操作已发送，等待回包', 'ore_free_sent62': '拾取操作已发送，等待回包'}.items():
 blob=feedback_value62.encode('utf-16le')+b'\0';extra_strings['d14_'+feedback_name62]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob

for receipt_name63,receipt_value63 in {'ore_action_nonce63': 'egskip63_action_nonce', 'ore_receipt_path63': '/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/mine-receipt63.txt', 'receipt_sent63': 'SENT', 'receipt_ack63': 'ACK', 'receipt_timeout63':'TIMEOUT', 'ore_main_busy63': '矿井等待主线请求回包或战斗结束；不发送新采矿操作'}.items():
 blob=receipt_value63.encode('utf-16le')+b'\0';extra_strings['d14_'+receipt_name63]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob

for receipt_store_name63,receipt_store_value63 in {'ore_receipt_value63':'egskip63_receipt_value','ore_receipt_exported63':'egskip63_receipt_exported'}.items():
 blob=receipt_store_value63.encode('utf-16le')+b'\0';extra_strings['d14_'+receipt_store_name63]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob

for slot_name64,slot_value64 in {'ore_farm_allow64':'egskip64_farm_allow','ore_farm_start64':'egskip64_farm_start'}.items():
 blob=slot_value64.encode('utf-16le')+b'\0';extra_strings['d14_'+slot_name64]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob

# 0.66 conservative fertilizer policy and durable duplicate protection.
for fert_name66,fert_value66 in {'fert_prefix66':'egskip_fertilizer66_plot_', 'fert_repeat66':'等待施肥后的新剩余时间，旧快照不重复消耗','fert_expected_prefix73':'egskip_fertilizer66_plot_expected73_','fert_previous73':'egskip_fertilizer73_previous'}.items():
 blob=fert_value66.encode('utf-16le')+b'\0';extra_strings['d14_'+fert_name66]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob

# 0.67 scheduler progress diagnostics and per-trial no-progress reconciliation.
for sched_name67,sched_value67 in dict({'last_send67':'egskip67_last_send','last_ack67':'egskip67_last_ack','sweep67':'egskip67_empty_checks','repair_farm67':'庄园查询已衔接回生长处理，解除错位阶段等待','trial_nochange67':'每日冒险回查次数未变化，暂缓5分钟而不重复领取；类型='},**{n:'egskip67_'+n for n in [prefix+str(i) for i in range(1,5) for prefix in ['trial_wait67_','trial_left67_','trial_ad67_']]},**{'diag28_'+n:n+'=' for n in ['serial_owner67','serial_since67','busy67','fast67','empty_checks67','farm_due67','farm_scan67','cat_due67','dispatch_due67','adventure_due67','cycle_due67','trial1_due67','trial2_due67','trial3_due67','trial4_due67','last_send67','last_ack67']}).items():
 blob=sched_value67.encode('utf-16le')+b'\0';extra_strings['d14_'+sched_name67]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob

# 0.68 resource-config-driven ad rewards and serialized domain claims.
for ads_name68,ads_value68 in {'ad_phase68': 'egskip68_ad_phase68', 'ad_item68': 'egskip68_ad_item68', 'ad_ready68': 'egskip68_ad_ready68', 'ad_due68': 'egskip68_resource_due_', 'ad_next68': 'egskip68_ad_next68', 'ad_before68': 'egskip68_ad_before68', 'ad_after68': 'egskip68_ad_after68', 'ad_summon_due68': 'egskip68_ad_summon_due68', 'ad_summon_ready68': 'egskip68_ad_summon_ready68', 'ad_mail_id68': 'egskip68_ad_mail_id68', 'ad_why68': 'egskip68_ad_why68', 'ad_cycle_due68': 'egskip68_cycle_due', 'ad_mail_due68': 'egskip68_mail_due_', 'ad_task_due68': 'egskip68_task_due_', 'cool58_access_all68': 'egskip_daily58_cool58_access_all68', 'ad_query68': 'ad_query68', 'ad_claim68': 'ad_claim68', 'ad_mail68': 'ad_mail68', 'ad_task68': 'ad_task68', 'ad_summon_query68': 'ad_summon_query68', 'ad_summon68': 'ad_summon68', 'access_all68': 'access_all68', 'ad_nochange68': '广告奖励回包次数未增加，稍后重新查询，不重复领取', 'ad_claim_note68': '领取资源广告奖励；资源=', 'ad_query68_status': '日常自动：查询资源广告奖励', 'ad_claim68_status': '日常自动：领取资源广告奖励', 'ad_mail68_status': '日常自动：领取广告邮件奖励', 'ad_task68_status': '日常自动：领取任务广告奖励', 'ad_summon_query68_status': '日常自动：查询召唤广告次数', 'ad_summon68_status': '日常自动：领取召唤广告奖励'}.items():
 blob=ads_value68.encode('utf-16le')+b'\0';extra_strings['d14_'+ads_name68]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob

# 0.46 planner mailbox and independent fast reroll state.
for name,value in {
 'full_path56':'/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/mine-full56.txt',
 'ore_snapshot_path49':'/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/mine-snapshot.txt',
 'ore_plan_path49':'/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/mine-plan.txt',
 'ore_skip_warning56':'/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/mine-skip-egg-warning',
 'ore_alert_path55':'/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/mine-alert.txt',
 'ore_mark_path50':'/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/mine-mark.txt',
 'ore_mark_receipt50':'/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/mine-mark-ready.txt',
 'ore_comma49':',','ore_colon49':':','ore_end49':'END46\n',
 'refine_alert_path49':'/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/refine-alert.txt',
 'farm_yield54':'采矿已回包，让位庄园检查/收获/施肥',
 'refine_work49':'refine_work49',
 'refine_grade_path49':'/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/refine-grade.txt',
 'refine_values_path49':'/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/refine-values.txt',
 'refine_calibrate49':'洗练等待：请先按当前属性校准SS和SSS等级',
 'refine_hit49':'洗练已暂停：命中勾选属性的目标品质，请锁定；手动点洗练可继续',
 'refine_rules_path76':'/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/refine-rules76.txt',
 'refine_rules_default76':'0\n3\n0\n1\n',
 'refine_count_hit76':'洗练已暂停：达到设置的SS/SSS条数；请手动保留，点游戏洗练可继续一次',
 'refine_rule_bad76':'洗练等待：暂停条件无效，请在暂停条件中设置数量或属性规则',
 'refine_keep_path71':'/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/refine-keep71.txt',
 'refine_default71':'\n攻击\n速度\nAttack\nSpeed\n',
 'refine_catalog_tag71':'C71,',
 'refine_resume71':'洗练继续：等待下一次结果',
 'refine_timeout49':'洗练回包超时，已暂停；确认结果后手动点洗练可继续',
 'refine_empty49':'洗练材料不足或全部锁定，已暂停',
}.items():
 blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
for name in 'refine_rules76 refine_oldrules76 refine_mode76 refine_need_ss76 refine_need_sss76 refine_include_locked76 refine_sss_count76 refine_export73 refine_export_last73 refine_export_at73 refine_keep71 refine_oldkeep71 refine_catalog71 refine_catalog_ix71 refine_catalog_item71 refine_attr71 refine_force71 refine_seq71 full_key56 full_key_now56 ore_mark50 ore_mark_want50 ore_mark_text50 ore_map49 ore_planraw49 ore_prev49 ore_nonce49 ore_seq49 ore_snap49 ore_tool49 refine_wait49 refine_ack49 refine_sent49 refine_halt49 refine_epoch49 refine_hero49 refine_count49 refine_new49 refine_quality49 refine_locked49 refine_rank49 refine_ss49 refine_config49 refine_values49 refine_alertkey49'.split():
 blob=(('egskip47_' if name in ['ore_mark50','ore_mark_want50','ore_mark_text50','ore_prev49','ore_nonce49'] else 'egskip46_')+name).encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob

for name in ['shop_price48','shop_currency48']:
 blob=('egskip48_'+name).encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
TRACE52_NAMES={'OnInit','OnItemUpdate','BindHeroInfo','BindRefineData','RefreshData'}
TRACE52={m.row.Rva:str(t.TypeName)+'.'+str(m.row.Name) for t in p.net.mdtables.TypeDef.rows for m in t.MethodList if m.row.Rva and str(m.row.Name) in TRACE52_NAMES}
for name,value in [('trace_enabled52','/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/trace-enabled'),('trace_work_path52','/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/last-work.txt'),('trace_ui_path52','/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/last-callback.txt')]+[('trace52_'+str(rv),text+' @'+hex(rv)) for rv,text in TRACE52.items()]+[(key,'egskip48_'+key) for key in ['last_ui52','last_ui_at52','scheduler_busy52']]:
 blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
for name,value in {'record_path53':'/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/mine-record-mode','events_path53':'/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/mine-demo-events.log','event_start53':'E53,','event_end53':'END53\n','record_error_text53':'矿井录制保存失败，请检查存储权限和空间；本次动作未记入'}.items():
 blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
for name in 'record_error53 record_stage53 record_wait53 record_tool53 record_index53 record_grid53 record_seq53 record_frame53'.split():
 blob=('egskip53_'+name).encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
for scheduling_name60 in ['farm_next58']+['cool58_'+x for x in 'quick_data afk_data friend_data farm_data cat_data town_data coin20_data daily_data world_data god_data brave_data summon_data fertilizer_data tower_data mine_ad_data26 farm19_data farm_gifts forge_data mine_self dispatch_data month_data task_data shop_data pass_open common_list arena_data activity_list guild_data27 phantom_data31'.split()]:
 value='egskip_daily58_'+scheduling_name60;blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+scheduling_name60]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
RECORD53_TOKEN=0x06000000+len(p.net.mdtables.MethodDef.rows)+2
PUMP34_TOKEN=0x06000000+len(p.net.mdtables.MethodDef.rows)+1
# Append File.WriteAllText(string,string); existing tokens and MethodDef row positions retain identity.
st=p.net.metadata.streams[b'#Strings'];bl=p.net.metadata.streams[b'#Blob'];newstrings=bytearray(meta[st.struct.Offset:st.struct.Offset+st.struct.Size]);newblob=bytearray(meta[bl.struct.Offset:bl.struct.Offset+bl.struct.Size]);nameidx=len(newstrings);newstrings+=b'WriteAllText\0';sigidx=len(newblob);newblob+=b'\x05\x00\x02\x01\x0e\x0e'
mr=p.net.mdtables.MemberRef;lastref=mr.rows[-1].struct;cut=lastref.get_file_offset()-metaoff+lastref.sizeof();assert lastref.sizeof()==12
write_token=0x0a000000+len(mr.rows)+1
newrows=[struct.pack('<III',mr.rows[0xd9-1].struct.Class_CodedIndex,nameidx,sigidx)]
def file_ref20(name,signature):
 ni=len(newstrings);newstrings.extend(name.encode()+b'\0');si=len(newblob);newblob.extend(compressed(len(signature))+signature);token=0x0a000000+len(mr.rows)+len(newrows)+1;newrows.append(struct.pack('<III',mr.rows[0xd9-1].struct.Class_CodedIndex,ni,si));return token
append20_token=file_ref20('AppendAllText',bytes.fromhex('0002010e0e'))
copy20_token=file_ref20('Copy',bytes.fromhex('0003010e0e02'))
ni=len(newstrings);newstrings+=b'ToLowerInvariant\0';si=len(newblob);newblob+=b'\x03\x20\x00\x0e';LOWER28_TOKEN=0x0a000000+len(mr.rows)+len(newrows)+1;newrows.append(struct.pack('<III',mr.rows[0x290-1].struct.Class_CodedIndex,ni,si))
def prefs_ref30(name,signature):
 ni=len(newstrings);newstrings.extend(name.encode()+b'\0');si=len(newblob);newblob.extend(compressed(len(signature))+signature);token=0x0a000000+len(mr.rows)+len(newrows)+1;newrows.append(struct.pack('<III',mr.rows[0x20a-1].struct.Class_CodedIndex,ni,si));return token
PREF_GET30=prefs_ref30('GetString',bytes.fromhex('00020e0e0e'))
PREF_SAVE30=prefs_ref30('Save',bytes.fromhex('000001'))
ADDED_LIST_REFS18={}
list_sigs=[p.net.mdtables.Field.rows[0x3bd0-1].Signature.value[1:],p.net.mdtables.MethodDef.rows[0x11c0-1].Signature.value[2:],p.net.mdtables.MethodDef.rows[0x5cd3-1].Signature.value[2:]]
list_sigs += [p.net.mdtables.Field.rows[v-1].Signature.value[1:] for v in [0x3b70]]+[p.net.mdtables.MethodDef.rows[v-1].Signature.value[2:] for v in [0x37ab,0x37a6,0x612e,0x2f6b,0x5dd9,0x27fe,0x168e]]
list_sigs.append(p.net.mdtables.Field.rows[0x3c9b-1].Signature.value[1:])
list_sigs += [p.net.mdtables.MethodDef.rows[0x6084-1].Signature.value[2:]]
for lsig in list_sigs:
 refs={str(m.Name):0x0a000001+j for j,m in enumerate(mr.rows) if m.Class.table.name=='TypeSpec' and m.Class.row.Signature.value==lsig}
 owner=next(m.struct.Class_CodedIndex for m in mr.rows if m.Class.table.name=='TypeSpec' and m.Class.row.Signature.value==lsig)
 for nm,signature in [('get_Count',bytes.fromhex('200008')),('get_Item',bytes.fromhex('2001130008'))]:
  if nm in refs:continue
  # Only a real indexable list may receive missing list member references.
  # IEnumerable<T> exposes GetEnumerator, not get_Count/get_Item.
  pos69=2;lead69=lsig[pos69]
  if lead69<128:base69=lead69
  elif lead69<192:base69=((lead69&63)<<8)|lsig[pos69+1]
  else:base69=((lead69&31)<<24)|(lsig[pos69+1]<<16)|(lsig[pos69+2]<<8)|lsig[pos69+3]
  tbl69=p.net.mdtables.TypeDef if base69&3==0 else p.net.mdtables.TypeRef
  owner_name69=str(tbl69.rows[(base69>>2)-1].TypeName)
  assert owner_name69 in ['List`1','IList`1','IReadOnlyList`1'],('invalid list member owner',owner_name69,nm)
  ni=len(newstrings);newstrings+=nm.encode()+b'\0';si=len(newblob);newblob+=compressed(len(signature))+signature
  refs[nm]=0x0a000000+len(mr.rows)+len(newrows)+1;newrows.append(struct.pack('<III',owner,ni,si))
 ADDED_LIST_REFS18[lsig]=refs
# ETTask<IResponse>.Coroutine uses the existing SDK generic definition.
# The closed task type is already used by API.CallCommand's awaiter.
ni=len(newstrings);newstrings+=b'Coroutine\0';si=len(newblob);newblob+=b'\x03\x20\x00\x01'
RPC_COROUTINE42=0x0a000000+len(mr.rows)+len(newrows)+1
newrows.append(struct.pack('<III',mr.rows[0x176e-1].struct.Class_CodedIndex,ni,si))
# Real Unity Component.GetComponentsInChildren<T>(bool), including inactive nodes.
ni=len(newstrings);newstrings+=b'GetComponentsInChildren\0';si=len(newblob);sig=bytes.fromhex('3001011d1e0002');newblob+=compressed(len(sig))+sig
RED83_COMPONENT_REF=0x0a000000+len(mr.rows)+len(newrows)+1
newrows.append(struct.pack('<III',mr.rows[0x238-1].struct.Class_CodedIndex,ni,si))
newrow=b''.join(newrows);meta[cut:cut]=newrow
for stream in p.net.metadata.streams.values():
 h=stream.struct.get_file_offset()-metaoff;off=stream.struct.Offset;size=stream.struct.Size
 struct.pack_into('<II',meta,h,off+(len(newrow) if off>=cut else 0),size+(len(newrow) if stream is p.net.metadata.streams[b'#~'] else 0))
th=p.net.mdtables.header;countoff=th.get_file_offset()-metaoff+24+4*int(th.MaskValid&((1<<10)-1)).bit_count();struct.pack_into('<I',meta,countoff,len(mr.rows)+len(newrows));struct.pack_into('<Q',meta,th.get_file_offset()-metaoff+16,th.MaskSorted&~(1<<10))
def clone_row34(table,updates):
 row=table.rows[-1].struct;start=row.get_file_offset();raw=bytearray(original[start:start+row.sizeof()]);offsets=sorted({row.get_field_absolute_offset(k)-start for k in updates}|{row.sizeof()})
 for field,value in updates.items():
  at=row.get_field_absolute_offset(field)-start;end=min(x for x in offsets if x>at);raw[at:end]=int(value).to_bytes(end-at,'little')
 return raw
def add_string34(value):
 index=len(newstrings);newstrings.extend(value.encode()+b'\0');return index
# One typed per-invocation cache for the resource config array. Append a
# local signature; preserve every original StandAloneSig token and row.
locals81=p.net.mdtables.StandAloneSig
sig81=len(newblob);locals_bytes81=bytes.fromhex('070408080e1d1c');newblob.extend(compressed(len(locals_bytes81))+locals_bytes81)
AD81_LOCAL_SIG=0x11000000+len(locals81.rows)+1
localrow81=clone_row34(locals81,{'Signature_BlobIndex':sig81})
localcut81=locals81.rows[-1].struct.get_file_offset()-metaoff+locals81.rows[-1].struct.sizeof()+len(newrow)
meta[localcut81:localcut81]=localrow81
for stream81 in p.net.metadata.streams.values():
 hdr81=stream81.struct.get_file_offset()-metaoff;off81,size81=struct.unpack_from('<II',meta,hdr81)
 struct.pack_into('<II',meta,hdr81,off81+(len(localrow81) if off81>=localcut81 else 0),size81+(len(localrow81) if stream81 is p.net.metadata.streams[b'#~'] else 0))
count81=th.get_file_offset()-metaoff+24+4*int(th.MaskValid&((1<<17)-1)).bit_count();struct.pack_into('<I',meta,count81,len(locals81.rows)+1)
# Close the EXISTING System.Linq.Enumerable.ToArray<T>(IEnumerable<T>)
# definition over ResourceTipsListConfig. Reuse its native generic signature;
# do not invent methods on IEnumerable or shift any original metadata tokens.
ms69=p.net.mdtables.MethodSpec
assert str(mr.rows[0x258-1].Name)=='ToArray'
assert str(mr.rows[0x258-1].Class.row.TypeName)=='Enumerable'
assert mr.rows[0x258-1].Signature.value==bytes.fromhex('1001011d1e00151281f9011e00')
inst69=ms69.rows[0x1d9-1];assert inst69.Instantiation.value==bytes.fromhex('0a0112817c')
AD69_TOARRAY=0x2b000000+len(ms69.rows)+1
row69=clone_row34(ms69,{'Method_CodedIndex':(0x258<<1)|1,'Instantiation_BlobIndex':inst69.struct.Instantiation_BlobIndex})
cut69=ms69.rows[-1].struct.get_file_offset()-metaoff+ms69.rows[-1].struct.sizeof()+len(newrow)+len(localrow81)
# Also close real config/Cast/ToArray definitions over HeroAttributeTypeConfig.
inst71=ms69.rows[0x100-1];assert inst71.Instantiation.value==bytes.fromhex('0a011250')
RF71_CONFIG=AD69_TOARRAY+1;RF71_CAST=AD69_TOARRAY+2;RF71_ARRAY=AD69_TOARRAY+3
rows71=[row69]
for ref71 in [(ms69.rows[0xfe-1].Method.row_index<<1),(ms69.rows[0x1d9-1].Method.row_index<<1),(0x258<<1)|1]:
 rows71.append(clone_row34(ms69,{'Method_CodedIndex':ref71,'Instantiation_BlobIndex':inst71.struct.Instantiation_BlobIndex}))
#83: real ad-exchange config, not resource obtain-navigation hints.
inst83=ms69.rows[0x48f-1]
AD83_CONFIG=AD69_TOARRAY+4;AD83_CAST=AD69_TOARRAY+5;AD83_ARRAY=AD69_TOARRAY+6
for ref83 in [(ms69.rows[0xfe-1].Method.row_index<<1),(ms69.rows[0x1d9-1].Method.row_index<<1),(0x258<<1)|1]:
 rows71.append(clone_row34(ms69,{'Method_CodedIndex':ref83,'Instantiation_BlobIndex':inst83.struct.Instantiation_BlobIndex}))
RED83_COMPONENTS=AD69_TOARRAY+7
rows71.append(clone_row34(ms69,{'Method_CodedIndex':((RED83_COMPONENT_REF&0xffffff)<<1)|1,'Instantiation_BlobIndex':ms69.rows[0x47-1].struct.Instantiation_BlobIndex}))
# Global live-scene transform roots, then include inactive descendants.
RED87_ROOTS=AD69_TOARRAY+8
rows71.append(clone_row34(ms69,{'Method_CodedIndex':(0x255<<1)|1,'Instantiation_BlobIndex':ms69.rows[0x47-1].struct.Instantiation_BlobIndex}))
added71=b''.join(rows71);meta[cut69:cut69]=added71
for stream69 in p.net.metadata.streams.values():
 hdr69=stream69.struct.get_file_offset()-metaoff;off69,size69=struct.unpack_from('<II',meta,hdr69)
 struct.pack_into('<II',meta,hdr69,off69+(len(added71) if off69>=cut69 else 0),size69+(len(added71) if stream69 is p.net.metadata.streams[b'#~'] else 0))
count69=th.get_file_offset()-metaoff+24+4*int(th.MaskValid&((1<<43)-1)).bit_count()
struct.pack_into('<I',meta,count69,len(ms69.rows)+len(rows71))
struct.pack_into('<Q',meta,th.get_file_offset()-metaoff+16,struct.unpack_from('<Q',meta,th.get_file_offset()-metaoff+16)[0]&~(1<<43))

# Native one-key comparators are assembly methods on a compiler-private nested
# type. Permit same-assembly use from MainScene without changing their logic.
compare_owner38=next(t for t in p.net.mdtables.TypeDef.rows if any(m.row_index==0x82d7 for m in t.MethodList))
compare_at38=compare_owner38.struct.get_field_absolute_offset('Flags')-metaoff
compare_flags38=struct.unpack_from('<I',meta,compare_at38)[0]
struct.pack_into('<I',meta,compare_at38,(compare_flags38&~7)|5)
td=p.net.mdtables.TypeDef;md=p.net.mdtables.MethodDef
obj34=next(j+1 for j,t in enumerate(p.net.mdtables.TypeRef.rows) if str(t.TypeName)=='Object' and str(t.TypeNamespace)=='System')
type34=clone_row34(td,{'Flags':0x100181,'TypeName_StringIndex':add_string34('DeferredDailyPump'),'TypeNamespace_StringIndex':add_string34('PixelHelper'),'Extends_CodedIndex':(obj34<<2)|1,'FieldList_Index':len(p.net.mdtables.Field.rows)+1,'MethodList_Index':len(md.rows)+1})
sig34=len(newblob);newblob.extend(b'\x03\x00\x00\x01')
method34=clone_row34(md,{'Rva':0,'ImplFlags':0,'Flags':0x96,'Name_StringIndex':add_string34('Run'),'Signature_BlobIndex':sig34,'ParamList_Index':len(p.net.mdtables.Param.rows)+1})
method34+=clone_row34(md,{'Rva':0,'ImplFlags':0,'Flags':0x96,'Name_StringIndex':add_string34('CaptureMineAction'),'Signature_BlobIndex':sig34,'ParamList_Index':len(p.net.mdtables.Param.rows)+1})
TD_CUT34=td.rows[-1].struct.get_file_offset()-metaoff+td.rows[-1].struct.sizeof()
MD_SHIFT34=len(type34);MD_CUT34=md.rows[-1].struct.get_file_offset()-metaoff+md.rows[-1].struct.sizeof()+MD_SHIFT34
meta[TD_CUT34:TD_CUT34]=type34;meta[MD_CUT34:MD_CUT34]=method34
for stream in p.net.metadata.streams.values():
 h=stream.struct.get_file_offset()-metaoff;off,size=struct.unpack_from('<II',meta,h);delta=(len(type34) if off>=TD_CUT34 else 0)+(len(method34) if off+MD_SHIFT34>=MD_CUT34 else 0)
 struct.pack_into('<II',meta,h,off+delta,size+(len(type34)+len(method34) if stream is p.net.metadata.streams[b'#~'] else 0))
for table,count in [(2,len(td.rows)+1),(6,len(md.rows)+2)]:
 count_at=th.get_file_offset()-metaoff+24+4*int(th.MaskValid&((1<<table)-1)).bit_count();struct.pack_into('<I',meta,count_at,count)
# Same-assembly automatic mining reads native UI busy markers; keep their
# identity and storage, grant only assembly access to these existing fields.
for field48 in [0x4661,0x465d,0x4659,0x464c,0x464f]:
 at48=p.net.mdtables.Field.rows[field48-1].struct.get_field_absolute_offset('Flags')-metaoff+MD_SHIFT34
 flags48=struct.unpack_from('<H',meta,at48)[0];struct.pack_into('<H',meta,at48,(flags48&~7)|3)
RED82_WORDS=['tog_mainui1','tog_mainui4','mainafk_package','mainafk_cheer','hero','boxwindow','firstcharge','shop','treasurewindow','treasurebox','chest','itembag','btn_hero','encourage','inspire','dispatch','btn_cat','catwindow','cattery','catsprite','catup','catlevel','catskill','catdetail','friendadd','btn_apply','applylist','申请','首充','商城','宝箱','背包','鼓舞','先贤','派遣','猫灵']
RED82_PASS=['buy','purchase','unlock','advanced','senior','activate','recharge','购买','激活']
for word82 in RED82_WORDS+RED82_PASS+['pass']:
 blob=word82.encode('utf-16le')+b'\0';extra_strings['red82_'+word82]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
for word83 in ['friendwindow','tog_page2']:
 blob=word83.encode('utf-16le')+b'\0';extra_strings['red83_'+word83]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
SWEEP83_BINDINGS=[('MainUI','MainUI',['Btn_firstCharge','Btn_mainShop','Tog_mainUI1','Tog_mainUI4']),('Main','MainUI',['Btn_firstCharge','Btn_mainShop','Tog_mainUI1','Tog_mainUI4']),('FriendWindow','FriendWindow',['Tog_page2']),('Friend','FriendWindow',['Tog_page2'])]
for cls83 in ['PassWindow','CommonPassWindow','ActyInternallyPassWindow','ArenaPassWindow']:
 types83=[t for t in p.net.mdtables.TypeDef.rows if str(t.TypeName)==cls83]
 if not types83:continue
 selectors83=set()
 for mm83 in types83[0].MethodList:
  if not mm83.row.Rva:continue
  try:bb83=read_method_body_from_bytes(p.get_data(mm83.row.Rva,200000))
  except:continue
  for ii83 in bb83.instructions:
   if ii83.opcode.name=='ldstr':
    vv83=p.net.user_strings.get(ii83.operand.value&0xffffff).value
    if vv83.startswith('Btn_') and any(ww83 in vv83.lower() for ww83 in ['buy','purchase','activate']):selectors83.add(vv83)
 if selectors83:SWEEP83_BINDINGS.append((cls83,cls83,sorted(selectors83)))
SWEEP83_MARKERS=['reddot','red_dot','redpoint','red_point','common_red','hotdot','img_red']
SWEEP83_STRINGS=set(SWEEP83_MARKERS+['Btn_mainafk_cheer','Btn_mainafk_package','egskip83_static_red_','egskip83_red_sweep_at','egskip83_red_sweep_armed'])
for vv83,cc83,ss83 in SWEEP83_BINDINGS:SWEEP83_STRINGS.update([vv83]+ss83)
for value83 in sorted(SWEEP83_STRINGS):
 blob=value83.encode('utf-16le')+b'\0';extra_strings['sweep83_'+value83]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
for key83,value83 in {'diag28_red_count83':'red_render_samples102=','diag28_red_cfg83':'red_render_last83=','red_mainui83':'MainUI','red_refresh83':'egskip83_red_refresh','red_cfg83':'egskip83_red_cfg','red_count83':'egskip83_red_count'}.items():
 blob=value83.encode('utf-16le')+b'\0';extra_strings['d14_'+key83]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
for key82,value82 in {'migration82':'egskip82_migration82','forge_sig82': 'egskip82_forge_sig82', 'forge_at82': 'egskip82_forge_at82', 'forge_current82': 'egskip82_forge_current82', 'friend_at82': 'egskip82_friend_at82', 'friend_target82': 'egskip82_friend_target82', 'phantom_token_due82': 'egskip82_phantom_token_due82', 'phantom_token_id82': 'egskip82_phantom_token_id82', 'phantom_token_before82': 'egskip82_phantom_token_before82', 'task_box82': 'task_box82', 'task_box82_status': '领取周常积分宝箱', 'friend_receive82': 'friend_receive82', 'friend_receive82_status': '领取好友赠送', 'claim_due82': 'egskip82_claim_due_'}.items():
 blob=value82.encode('utf-16le')+b'\0';extra_strings['d14_'+key82]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
for key81,value81 in {'ad_summon_next81':'egskip81_summon_next','guild_day_closed81':'egskip81_guild_closed_','ad_day_probe81':'egskip81_ad_no_way_','ad_no_way81':'今日没有可领广告途径，等服务器次日刷新；资源=','ad_gap81':'egskip81_ad_query_due','ad_query_id81':'资源广告查询；资源=','mine_team_reply81':'后台抢矿阵容回包（目标/无对手阵容）：','diag28_ad_item81':'ad_item81=','diag28_ad_phase81':'ad_phase81=','diag28_ad_due81':'ad_due81='}.items():
 blob=value81.encode('utf-16le')+b'\0';extra_strings['d14_'+key81]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
for key80,value80 in {'cat_claim_sig80':'egskip80_cat_claim_sig','cat_claim_at80':'egskip80_cat_claim_at','cat_wait80':'猫灵领取后状态未变化，暂缓60秒并让出队列','guild_base_due80':'egskip80_guild_base_due','guild_base_owner80':'egskip80_guild_base_owner','guild_base80':'guild_base80','guild_base80_status':'查询公会基础与签到状态','diag28_guild_base_due80':'guild_base_due80=','diag28_guild_due80':'guild_due80='}.items():
 blob=value80.encode('utf-16le')+b'\0';extra_strings['d14_'+key80]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
for combat_key79 in ['combat_god79','combat_world79','combat_mine79']:
 value='egskip79_'+combat_key79;blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+combat_key79]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
for name,value in {'trial_refresh89':'trial_refresh89','trial_refresh89_status':'刷新已到期的试炼次数','trial_state89':'试炼真实回包（类型/普通/广告/恢复秒）：','trial_wait89':'试炼按自身恢复时间等待（类型/下次查询）：','diag28_trial_state89':'trial_state89='}.items():
 blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
for i in range(1,5):
 value='egskip89_trial_refresh_at_'+str(i);blob=value.encode('utf-16le')+b'\0';extra_strings['d14_trial_refresh_at89_'+str(i)]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob

for name,value in {'wallet_path':'/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/wallet-today.txt','wallet_zero':'0',**{k:'egskip93_'+k for k in ['wallet_at','wallet_dirty','wallet_history','wallet_history_key','wallet_coin_in','wallet_coin_out','wallet_gem_in','wallet_gem_out']}}.items():
 blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
for name,value in {'treasure_enable_path':'/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/treasure-detect.enabled','treasure_sep':'|','treasure_path':'/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/treasure-board.txt','treasure_header':'TREASURE98\n','treasure_end':'\nEND98'}.items():
 blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
for name,value in {'red_sample102': 'egskip102_red_sample102', 'summon_uncertain102': 'egskip102_summon_uncertain102', 'summon_before_type102': 'egskip102_summon_before_type102', 'summon_before_ticket102': 'egskip102_summon_before_ticket102', 'budget_day102': 'egskip102_budget_day102', 'budget_used102': 'egskip102_budget_used102', 'budget_calls102': 'egskip102_budget_calls102', 'budget_limit102': 'egskip102_budget_limit102', 'budget_log102':'egskip102_budget_log102', 'dispatch_price102': 'egskip102_dispatch_price102', 'pass_delay102': 'egskip102_pass_delay102', 'hint_last102': 'egskip102_hint_last102', 'hint_at102': 'egskip102_hint_at102', 'pass_fail102_0': 'egskip102_pass_fail102_0', 'pass_fail102_1': 'egskip102_pass_fail102_1', 'pass_fail102_2': 'egskip102_pass_fail102_2', 'pass_fail102_3': 'egskip102_pass_fail102_3', 'pass_due102_0': 'egskip102_pass_due102_0', 'pass_due102_1': 'egskip102_pass_due102_1', 'pass_due102_2': 'egskip102_pass_due102_2', 'pass_due102_3': 'egskip102_pass_due102_3', 'dispatch_budget_path102': '/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/dispatch-budget102.txt', 'rewards_idle102': '本轮可领奖励已清空；未达标任务等待进度变化，5分钟复查', 'rewards_ready102': '仍有可领奖励未确认，60秒后核对', 'pass_timeout102': '通行证分类超时/下次等待秒', 'pass_send102': '通行证列表请求分类', 'pass_ack102': '通行证回包分类/期望分类', 'summon_uncertain_text102': '单抽结果待核对，暂停继续消耗；查询免费状态和召唤券后再确认', 'summon_confirmed102': '已通过免费状态或召唤券变化核对单抽，不重复补发', 'budget_stop102': '派遣已达每日预算，停止耗钻刷新/加速；预算占用/上限', 'budget_cost102': '派遣本次预留钻石/今日预算占用/耗钻请求数'}.items():
 blob=value.encode('utf-16le')+b'\0';extra_strings['d14_'+name]=0x70000000+len(usbytes);usbytes+=compressed(len(blob))+blob
for stream,data in [(st,newstrings),(bl,newblob)]:
 at=(len(meta)+3)&~3;meta+=b'\0'*(at-len(meta))+data;struct.pack_into('<II',meta,stream.struct.get_file_offset()-metaoff,at,len(data))
uspos=(len(meta)+3)&~3;meta+=b'\0'*(uspos-len(meta))+usbytes;hdr=us.struct.get_file_offset()-metaoff;struct.pack_into('<II',meta,hdr,uspos,len(usbytes))
tickrow=p.net.mdtables.MethodDef.rows[0x64d6-1].struct
flagoff=tickrow.get_field_absolute_offset('Flags')-metaoff+MD_SHIFT34
struct.pack_into('<H',meta,flagoff,(struct.unpack_from('<H',meta,flagoff)[0]&~7)|6)
# Extend the last PE section (no spare section-header slot).
out=bytearray(original);last=p.sections[-1];baseoff=len(out);baserva=last.VirtualAddress+baseoff-last.PointerToRawData;payload=bytearray();info=[]
class IL:
 def __init__(self): self.code=bytearray();self.labels={};self.fix=[]
 def add(self,x): self.code+=x
 def mark(self,k): self.labels[k]=len(self.code)
 def jump(self,o,k): self.fix.append((len(self.code),o,k));self.code+=b'\0'*5
 def finish(self):
  for at,o,k in self.fix:self.code[at:at+5]=br(o,at,self.labels[k])
  return bytes(self.code)
def exists(a,bit):a.add(op(0x72,paths[bit])+op(0x28,0x0a0000e1))
def gate_code(rva,bit,origlen):
 a=IL()
 if rva in [0x921d8,0x3d0c9] or rva in AUDIT85_SEND:a.add(b'\x16')
 elif rva in [0x8280c,0x17cff0,0x17d3d8,0x81d24]:
  exists(a,64);a.jump(0x39,'no')
  a.add(b'\x02')
  if rva not in [0x8280c,0x81d24]:a.add(op(0x7b,0x4004d2c if rva==0x17cff0 else 0x4004d36))
  a.add(op(0x7b,0x4004061)+b'\x17');a.jump(0x3b,'no')
  if rva==0x81d24:
   a.add(b'\x02'+op(0x7b,0x4004064));a.jump(0x39,'no');a.add(b'\x02'+op(0x7b,0x4004064)+op(0x6f,0x06005c82));a.jump(0x39,'no')
  a.add(b'\x17');a.jump(0x38,'test');a.mark('no');a.add(b'\x16')
 elif rva==0x7aecd:exists(a,64);exists(a,16);a.add(b'\x5f')
 elif rva==0xf503f:exists(a,262144);exists(a,65536);a.add(b'\x60')
 elif rva in PROGRESS82 or rva in COMBAT79_PUSH or rva in NATIVE41_RVAS or rva==MINE_REPLY78:a.add(b'\x16')
 elif rva in [0xf2efc,0x11d4f8]:a.add(b'\x16')
 elif rva==0x5cbe8:num14(a,'reply_bg');exists(a,131072);a.add(b'\x60')
 elif rva in DISPATCH32_EVENTS and rva not in DAILY14_HOOKS:a.add(b'\x16')
 elif rva in DAILY14_HOOKS:num14(a,'reply_bg')
 elif rva==WALLET_RVA93 or rva in MANUAL27 or rva in [0x45400,0xe3cc,0xe683,0x7f6e4,0x43dc8,0x41d53,0xc2b98,0x4b520,0x64cd8,0x3b92c,0xd9998,0x44ce7]:a.add(b'\x16')
 elif rva==0x65d34 or rva==0x7ccc8 or rva==ORE49_SEND_RVA or rva in ORE49_INPUT_RVAS or rva==CAL50_RVA or rva in REFINE49_RVAS:a.add(b'\x16')
 elif rva==0x162654:exists(a,64)
 elif rva==0xea1cc:exists(a,8);exists(a,262144);a.add(b'\x60')
 elif rva==0xccddf:
  exists(a,64);a.jump(0x39,'no');exists(a,16384);a.jump(0x39,'no');a.add(op(0x28,0x0a0004bf)+op(0x6f,0x06005c93)+b'\x1c');a.jump(0x40,'no');a.add(b'\x17');a.jump(0x38,'test');a.mark('no');a.add(b'\x16')
 elif rva in [0x124c84,0x19de74]:
  exists(a,64);a.jump(0x39,'no');exists(a,16384);a.jump(0x39,'no')
  a.add(op(0x28,0x0a000961)+op(0x7b,0x4003d75)+b'\x1f\x0d');a.jump(0x3b,'yes')
  a.add(op(0x28,0x0a000961)+op(0x7b,0x4003d75)+b'\x1f\x34');a.jump(0x40,'no')
  a.mark('yes');a.add(b'\x17');a.jump(0x38,'test');a.mark('no');a.add(b'\x16')
 elif rva==0xed9d0:a.add(b'\x17') # attach an idle observer even when currently disabled
 elif rva in [0xef80b,0xef75f,0xeefbc]:
  exists(a,4096);exists(a,131072);a.add(b'\x60')
 elif rva==0x8f0fc:
  # The retired bit4 must not reopen the game's main auto mode behind the visible OFF switch.
  exists(a,32);a.jump(0x39,'no');mine_scene_guard63(a,'no');a.add(b'\x17');a.jump(0x38,'test');a.mark('no');a.add(b'\x16')
 elif rva==0x1825cc:
  exists(a,32) # Main auto/retry is owned only by the visible main switch.
 elif rva==0x18f010:
  exists(a,2);a.jump(0x3a,'yes');exists(a,2048);a.jump(0x39,'no')
  a.add(op(0x28,0x0a0004bf)+op(0x6f,0x06005c93)+b'\x1a');a.jump(0x3b,'yes')
  a.add(op(0x28,0x0a0004bf)+op(0x6f,0x06005c93)+b'\x1e');a.jump(0x40,'no')
  a.mark('yes');a.add(b'\x17');a.jump(0x38,'test');a.mark('no');a.add(b'\x16')
 elif rva in [0x14a994,0x14ac74,0x14b0ce]:
  a.add(b'\x02'+op(0x7b,0x4004766)+op(0x7b,0x4003ce9)+b'\x18');a.jump(0x40,'chest')
  exists(a,256);exists(a,1024);a.add(b'\x60');a.jump(0x38,'test')
  a.mark('chest');exists(a,128);exists(a,512);a.add(b'\x60')
 elif rva in [0x91b88,0x182a7c,0x918bc]:
  exists(a,128);exists(a,512);a.add(b'\x60')
 elif rva in [0x14c9e8,0x14c60c,0x14b274,0x14b90c,0x14bbb0]:
  exists(a,256);exists(a,1024);a.add(b'\x60')
 elif rva==0x18f50c:
  exists(a,2048);a.jump(0x39,'no');a.add(op(0x28,0x0a0004bf)+op(0x6f,0x06005c93)+b'\x1a');a.jump(0x3b,'yes')
  a.add(op(0x28,0x0a0004bf)+op(0x6f,0x06005c93)+b'\x1e');a.jump(0x40,'no')
  a.mark('yes');a.add(b'\x17');a.jump(0x38,'test');a.mark('no');a.add(b'\x16')
 elif rva in [0x7121d,0x83f4c]:
  exists(a,64);a.jump(0x39,'no')
  if rva==0x83f4c:a.add(b'\x03');a.jump(0x3a,'no') # runMode must be normal window (0)
  a.add(op(0x28,0x0a0004bf)+op(0x6f,0x06005c93)+b'\x1a');a.jump(0x3b,'yes')
  a.add(op(0x28,0x0a0004bf)+op(0x6f,0x06005c93)+b'\x1e');a.jump(0x40,'no')
  a.mark('yes');a.add(b'\x17');a.jump(0x38,'test');a.mark('no');a.add(b'\x16')
 elif rva in TREASURE98_RVAS:a.add(b"\x16")
 else:exists(a,bit)
 a.mark('test');at=len(a.code);a.add(op(0x3a,origlen));return a.finish()
def log(a,name):
 a.add(op(0x72,logs[name])+op(0x28,0x0a000052))
 if name in ['AUTO_BOX','AUTO_SUMMON','AUTO_TOWER','DISPATCH_REFRESH']:main_log21(a,'action_'+name)
def direct_prefix():
 a=IL();exists(a,32);a.jump(0x39,'end');a.add(recover_main19());log(a,'DIRECT_POLL')
 for field,want,label in [(0x4003d37,True,'DIRECT_LOCKED'),(0x4003d4c,True,'DIRECT_BACKGROUND'),(0x4003d4b,False,'DIRECT_BUSY')]:
  a.add(op(0x28,0x0a0000bb)+op(0x7b,field));a.jump(0x39 if want else 0x3a,label)
 # Match the manual challenge route; IsReadyBattle and GetTopPopup are not manual-entry blockers.
 a.add(op(0x28,0x0a0000bb)+op(0x7b,0x4003d39)+op(0x72,on)+op(0x28,0x0a000085));a.jump(0x3a,'request')
 a.add(op(0x28,0x0a0000bb)+op(0x72,on)+op(0x7d,0x4003d39)+b'\x02'+op(0x28,0x060064e2))
 a.mark('request');log(a,'DIRECT_REQUEST');a.add(op(0x28,0x0a00076f)+op(0x6f,0x060050e4));a.jump(0x38,'end')
 for name in ['DIRECT_LOCKED','DIRECT_BACKGROUND','DIRECT_BUSY']:a.mark(name);log(a,name);a.jump(0x38,'end')
 a.mark('end');return a.finish()
def main_trace(rva):
 a=IL();exists(a,16);a.jump(0x39,'end');a.add(b'\x02')
 if rva!=0x8280c:a.add(op(0x7b,0x4004d2c))
 a.add(op(0x7b,0x4004061)+b'\x17');a.jump(0x40,'end');log(a,'MAIN_START_NATIVE' if rva==0x8280c else 'MAIN_END_NATIVE');a.mark('end');return a.finish()
def tower_trace(rva):
 a=IL();exists(a,64);a.jump(0x39,'end')
 if rva==0x45448:log(a,'TOWER_INTENT')
 else:
  a.add(b'\x03' if rva==0x81c04 else b'\x02'+op(0x7b,0x4004061));a.jump(0x3a,'end')
  a.add(op(0x28,0x0a0004bf)+op(0x6f,0x06005c93)+b'\x1a');a.jump(0x3b,'emit')
  a.add(op(0x28,0x0a0004bf)+op(0x6f,0x06005c93)+b'\x1e');a.jump(0x40,'end')
  a.mark('emit');log(a,'TOWER_INIT' if rva==0x81c04 else 'TOWER_START')
 a.mark('end');return a.finish()
def due(a,seconds):
 a.add(b'\x16'+op(0x28,0x06004f0c)+b'\x20'+struct.pack('<i',seconds)+b'\x6a\x5d');a.jump(0x3a,'end')
def top_is_self(a):
 a.add(op(0x28,0x06004edd)+b'\x02'+op(0x28,0x0a000051));a.jump(0x39,'end')
def item_count(a,item):a.add(op(0x28,0x0a00048f)+b'\x20'+struct.pack('<i',item)+op(0x6f,0x0600602c))
def auto_box():
 a=IL();exists(a,512);a.jump(0x39,'end');log(a,'BOX_POLL')
 a.add(op(0x28,0x06004edd)+b'\x14'+op(0x28,0x0a000051));a.jump(0x3a,'owner_ok')
 a.add(op(0x28,0x06004edd)+b'\x02'+op(0x7b,0x40041ce)+op(0x28,0x0a000051));a.jump(0x3a,'owner_ok')
 a.add(b'\x02'+op(0x7b,0x40041cf));a.jump(0x39,'popup')
 a.add(op(0x28,0x06004edd)+b'\x02'+op(0x7b,0x40041cf)+op(0x28,0x0a000051));a.jump(0x39,'popup')
 a.mark('owner_ok');get_stored(a,'box_pending');inventory_epoch(a,513,'inventory_busy_');a.add(op(0x28,0x0a000085));a.jump(0x3a,'pending')
 for field in [0x40041cc,0x40041c5,0x40041c4]:a.add(b'\x02'+op(0x7b,field));a.jump(0x39,'end')
 a.add(b'\x02'+op(0x7b,0x40041cc)+op(0x6f,0x0a000118));a.jump(0x39,'inactive')
 a.add(op(0x28,0x0a0000b6)+op(0x7b,0x4003aa7));a.jump(0x39,'input_lock')
 a.add(op(0x28,0x0a00071a)+op(0x7b,0x4003d68));a.jump(0x3a,'score_busy')
 # Only already-owned boxes, in the currently selected native quantity.
 a.add(b'\x02'+op(0x7b,0x40041c4)+b'\x18\x94\x16');a.jump(0x3e,'end')
 a.add(op(0x28,0x0a00048f)+b'\x20'+struct.pack('<i',41001)+b'\x02'+op(0x7b,0x40041c3)+b'\x58'+op(0x6f,0x06006029))
 a.add(b'\x02'+op(0x7b,0x40041c4)+b'\x18\x94\x6a');a.jump(0x3f,'end')
 log(a,'AUTO_BOX');a.add(b'\x02'+op(0x28,0x060064fa));a.jump(0x38,'end')
 for label,name in [('popup','BOX_POPUP'),('pending','BOX_PENDING'),('inactive','BOX_INACTIVE'),('input_lock','BOX_INPUT_LOCK'),('score_busy','BOX_SCORE_BUSY')]:a.mark(label);log(a,name);a.jump(0x38,'end')
 a.mark('end');return a.finish()
def auto_summon():
 a=IL();exists(a,1024);a.jump(0x39,'end');log(a,'SUMMON_POLL');top_is_self(a);inventory_busy(a,'summon_pending',1025);a.add(op(0x28,0x0a0000b6)+op(0x7b,0x4003aa7));a.jump(0x39,'end')
 # The original mask hides this button while a summon is pending.
 a.add(b'\x02'+op(0x72,tok_at(0x14a994,0x86))+b'\x16\x14'+op(0x6f,0x0a00046d)+op(0x6f,0x0a000118));a.jump(0x39,'end')
 item_count(a,40011);a.add(b'\x1f\x0a\x6a');a.jump(0x3f,'single')
 log(a,'AUTO_SUMMON');a.add(b'\x02\x16'+op(0x28,0x06007718));a.jump(0x38,'end')
 a.mark('single');item_count(a,40011);a.add(b'\x17\x6a');a.jump(0x3f,'end')
 log(a,'AUTO_SUMMON');a.add(b'\x02\x17'+op(0x28,0x06007718));a.mark('end');return a.finish()
def tower_data(a):a.add(op(0x28,0x0a000653)+op(0x28,0x0a000653)+op(0x7b,0x4003b07)+op(0x6f,0x06005dc1))
def next_floor(a):tower_data(a);a.add(op(0x6f,0x06000f24)+b'\x17\x58')
def tower_config(a):a.add(op(0x28,0x0a000653)+op(0x7b,0x4003b07)+op(0x8c,0x01000183)+op(0x28,0x2b000173))
def auto_tower():
 a=IL();exists(a,2048);a.jump(0x39,'end');due(a,4)
 a.add(op(0x28,0x06004edd)+op(0x75,0x0200106b));a.jump(0x39,'end')
 tower_data(a);a.jump(0x39,'end');tower_config(a);a.jump(0x39,'end')
 tower_config(a);a.add(op(0x7b,0x040001ed)+op(0x28,0x06004e35)+b'\x16\x6a');a.jump(0x43,'end')
 # Pause on missing formation; never open a formation/buy/advertisement flow automatically.
 a.add(op(0x28,0x0a000653)+op(0x6f,0x06005dc8));a.jump(0x39,'end')
 a.add(op(0x28,0x0a000653)+op(0x6f,0x06005dc8)+op(0x6f,0x0a0003ee));a.jump(0x39,'end')
 next_floor(a);a.add(op(0x28,0x0a000653)+op(0x28,0x0a000653)+op(0x7b,0x4003b07)+op(0x6f,0x06005dc5));a.jump(0x42,'end')
 a.add(op(0x28,0x0a000653));next_floor(a);a.add(op(0x7d,0x4003b0a))
 log(a,'AUTO_TOWER');a.add(op(0x28,0x0a000478));next_floor(a)
 a.add(op(0x28,0x0a000653)+op(0x6f,0x06005dc7)+op(0x28,0x0a000653)+op(0x7b,0x4003b02)+op(0x28,0x0a000653)+op(0x7b,0x4003b03)+op(0x6f,0x06004fb6))
 a.mark('end');return a.finish()
def tower_win_changed():
 a=IL();a.add(op(0x28,0x0a0004bf)+op(0x6f,0x06005c93)+b'\x1a');a.jump(0x3b,'set')
 a.add(op(0x28,0x0a0004bf)+op(0x6f,0x06005c93)+b'\x1e');a.jump(0x40,'finish')
 a.mark('set');a.add(op(0x28,0x0a000653));exists(a,2048);a.add(b'\x16\xfe\x01'+op(0x7d,0x4003b0b))
 a.mark('finish');at=len(a.code);a.add(br(0x38,0x3c4+at,0x498));return patched(0x18f010,[(0x3c4,0x419,a.finish())])

# V08: phantom summon keeps the request/event and accelerates the native timeline.
methods.append((0x94ba0,8192,patched(0x94ba0,[(0x47,0x4c,b'\x22'+struct.pack('<f',60.0))]),0))
# Bind every reward, omit only the per-item new-animal reveal and its 100ms pacing.
methods.append((0x18e81c,8192,patched(0x18e81c,[(0x1a6,0x1b2,br(0x38,0x1a6,0x284)),(0x289,0x28b,b'\x17')]),0))
def close_later(target=b'\x02',method=0x0a0000ba):
 return b'\x17\x6a'+target+b'\xfe\x06'+struct.pack('<I',method)+op(0x73,0x0a0000ab)+op(0x28,0x06004eee)+b'\x26'
# Schedule closure only AFTER the awaited reward binding has completed successfully.
methods.append((0x18e738,8192,patched(0x18e738,[(0x73,0x94,close_later(b'\x07'))]),0))
# Restore full native initialization and disposal; omit only presentation timers.
for arena_rva in [0x11d8cc,0x13a340]:
 c=bytearray(code(arena_rva));b=body(arena_rva)
 for i in b.instructions:
  if i.opcode.name=='call' and getattr(i.operand,'value',0)==0x06004eef:
   c[i.offset-b.header_size:i.offset-b.header_size+5]=b'\x26\x26\x16\x6a\x00'
 assert c[-1]==0x2a
 methods.append((arena_rva,16384,bytes(c[:-1])+close_later()+b'\x2a',0))
# The full portrait result page is SummonTenWindow, separate from SummonResultWindow.
# Keep all transformations and reward binding; suppress its two presentation timers.
c=bytearray(code(0x14b274));b=body(0x14b274)
for i in b.instructions:
 if i.opcode.name=='call' and getattr(i.operand,'value',0)==0x06004eef:
  c[i.offset-b.header_size:i.offset-b.header_size+5]=b'\x26\x26\x16\x6a\x00'
methods.append((0x14b274,256,bytes(c),0))
# Called last by native OnInit: release its lock before closing, after synchronous binding.
methods.append((0x14b90c,256,b'\x02'+op(0x28,0x06007713)+close_later()+b'\x2a',0))
methods.append((0x14bbb0,256,patched(0x14bbb0,[(0xc,0x20,b'\x17')]),0))
# Multi-team arena: after native page start, run its existing Skip handler on every team.
many=code(0x124c84);assert many[-1]==0x2a
many_skip=op(0x73,0x6008493)+b'\x25\x02'+op(0x7d,0x40053c3)+b'\x14\x14'+op(0x28,0x6008494)
methods.append((0x124c84,16384,many,0))
methods.append((0x19de74,16384,patched(0x19de74,[(0x41,0x46,b'\x17')]),0))
# Dispatch polling reuses the original timer's typed list/enumerator/task locals.
methods.append((0xef814,4096,code(0xef814),0))
def dispatch_epoch(a,prefix):
 exists(a,4097);a.jump(0x39,prefix+'alt');a.add(op(0x72,extra_strings['yes']));a.jump(0x38,prefix+'done');a.mark(prefix+'alt');a.add(op(0x72,extra_strings['alternate']));a.mark(prefix+'done')
def store(a,value):
 a.add(op(0x72,extra_strings['dispatch_latch']));dispatch_epoch(a,'save_');a.add(op(0x28,0x06004ec1))
def dispatch_config(a):a.add(b'\x09'+op(0x6f,0x060027e9)+op(0x8c,0x01000183)+op(0x28,0x2b00049b))
def dispatch_base(a):a.add(b'\x17'+op(0x8c,0x0100014a)+op(0x28,0x2b00049c))
def auto_dispatch():
 a=IL();dispatch_native_guard32(a);exists(a,4096);a.jump(0x39,'end');reserve_for_refresh(a)
 top_is_self(a)
 exists(a,131072);a.jump(0x3a,'skip_old_latch');a.add(op(0x72,extra_strings['dispatch_latch'])+op(0x28,0x06004ec0));dispatch_epoch(a,'check_');a.add(op(0x28,0x0a000085));a.jump(0x3a,'end');a.mark('skip_old_latch')
 a.add(b'\x02'+op(0x7b,0x4004472));a.jump(0x3a,'end')
 a.add(op(0x28,0x0a000647)+op(0x7b,0x4003af3));a.jump(0x39,'end')
 a.add(op(0x28,0x0a000647)+op(0x7b,0x4003af3)+op(0x6f,0x060027fe)+b'\x0a\x06');a.jump(0x39,'end')
 a.add(b'\x16\x0b\x06'+op(0x6f,0x0a000648)+b'\x0c');a.jump(0x38,'next')
 a.mark('task');a.add(b'\x12\x02'+op(0x28,0x0a000649)+b'\x0d\x09');a.jump(0x39,'invalid')
 a.add(b'\x09'+op(0x6f,0x060027eb));a.jump(0x3a,'next')
 dispatch_config(a);a.jump(0x39,'invalid');dispatch_config(a);a.add(op(0x7b,0x040002df));a.jump(0x39,'invalid')
 dispatch_config(a);a.add(op(0x7b,0x040002df)+b'\x8e\x69\x16');a.jump(0x3e,'invalid')
 a.add(b'\x07\x17\x58\x0b');dispatch_config(a);a.add(op(0x7b,0x040002df)+b'\x16\x94\x20'+struct.pack('<i',40011));a.jump(0x3b,'found')
 a.mark('next');a.add(b'\x12\x02'+op(0x28,0x0a00064a));a.jump(0x3a,'task');a.jump(0x38,'dispose')
 a.mark('found');store(a,'yes');log(a,'DISPATCH_FOUND');a.add(b'\x15\x0b');a.jump(0x38,'dispose')
 a.mark('invalid');a.add(b'\x15\x0b')
 a.mark('dispose');a.add(b'\x12\x02\xfe\x16'+struct.pack('<I',0x1b0005aa)+op(0x6f,0x0a000019)+b'\x07\x16');a.jump(0x3e,'end')
 dispatch_base(a);a.jump(0x39,'end')
 dispatch_base(a);a.add(op(0x7b,0x040002ea)+b'\x16');a.jump(0x3e,'end') # invalid/nonpositive price => pause
 item_count(a,1001);dispatch_base(a);a.add(op(0x7b,0x040002ea)+b'\x6a');a.jump(0x3f,'end')
 log(a,'DISPATCH_REFRESH');a.add(b'\x02'+op(0x28,0x06006dba))
 a.mark('end');return a.finish()


# V09: native ordinary StartBattle and DoBattleEnd remain untouched.
# BattleWindow's own manual-skip handler uses its bound Battle object.
native_arena=code(0xccddf);assert native_arena[-1]==0x2a
arena_skip=op(0x73,0x0600814a)+b'\x25\x02'+op(0x28,0x0a00004f)+op(0x6f,0x2b0003e7)+op(0x7d,0x4005074)+b'\x14\x14'+op(0x28,0x0600814b)
# Bind the exact native Battle reference via the original closure held in OnInit.
# The original prefab child name is read from OnInit below, verified by the build assertion.
methods.append((0xccddf,16384,native_arena,0))
# Feeding: accelerate only presentation, keep server updates and completion listeners.
methods.append((0x12a260,32768,patched(0x12a260,[(a,a+5,b'\x22'+struct.pack('<f',30.0)) for a in [0x6e,0x8e,0xbf,0xdf]]),0))
methods.append((0x129d6c,32768,patched(0x129d6c,[(a,a+5,b'\x22'+struct.pack('<f',30.0)) for a in [0x48,0x74]]),0))
methods.append((0x129e28,32768,patched(0x129e28,[(0x170,0x175,b'\x22'+struct.pack('<f',0.02))]),0))
methods.append((0x12a3fa,32768,patched(0x12a3fa,[(0x12,0x17,b'\x22'+struct.pack('<f',30.0))]),0))
# Run the next refresh AFTER the server update and original list binding; keep the 1s countdown unchanged.
methods.append((0xef80b,4096,b'',0))
# The completion notification may arrive after the list notification; recheck on the next UI frame.
c=code(0xef75f);assert c[-1]==0x2a
methods.append((0xef75f,4096,c[:-1]+b'\x02'+op(0x28,0x06006da7)+b'\x2a',0))
methods.append((0xeefbc,4096,patched(0xeefbc,[(0x1,0x3,b'\x1f\x10')]),0))

# V10 shared operation state. Task ID matching prevents unrelated updates unlocking a request.
def get_stored(a,key):a.add(op(0x72,extra_strings[key])+op(0x28,0x06004ec0))
def set_stored(a,key,val):a.add(op(0x72,extra_strings[key])+op(0x72,extra_strings[val])+op(0x28,0x06004ec1))
def operation_epoch(a,prefix):
 exists(a,131073);a.jump(0x39,prefix+'alt');a.add(op(0x72,extra_strings['yes']));a.jump(0x38,prefix+'done');a.mark(prefix+'alt');a.add(op(0x72,extra_strings['alternate']));a.mark(prefix+'done')
def busy_operation(a):
 get_stored(a,'operation_epoch');operation_epoch(a,'busy_');a.add(op(0x28,0x0a000085));a.jump(0x3a,'end')
def remaining(a):a.add(op(0x28,0x0a000647)+op(0x7b,0x4003af3)+op(0x6f,0x060027fa))
def quota_guard(a):
 a.add(op(0x72,reserve_updating)+op(0x28,0x0a0000e1));a.jump(0x3a,'end')
 for n in range(31):
  a.add(op(0x72,reserve_paths[n])+op(0x28,0x0a0000e1));a.jump(0x39,'quota_next'+str(n));remaining(a);a.add(op(0x20,n));a.jump(0x43,'end');a.jump(0x38,'quota_done');a.mark('quota_next'+str(n))
 remaining(a);a.add(b'\x19');a.jump(0x43,'end');a.mark('quota_done')
def id_string(a,idcode):a.add(idcode+op(0x8c,0x01000183)+op(0x6f,0x0a0000ec))
def mark_operation(a,idcode,kind):
 a.add(op(0x72,extra_strings['operation_id']));id_string(a,idcode);a.add(op(0x28,0x06004ec1));set_stored(a,'operation_kind',kind)
 a.add(op(0x72,extra_strings['operation_epoch']));operation_epoch(a,'mark_'+str(len(a.code))+'_');a.add(op(0x28,0x06004ec1))
def acknowledge(idcode,nullable=False,opening=False):
 a=IL()
 if nullable:a.add(b'\x03');a.jump(0x39,'end')
 if opening:
  get_stored(a,'operation_kind');a.add(op(0x72,extra_strings['opening'])+op(0x28,0x0a000085));a.jump(0x39,'end')
 get_stored(a,'operation_id');id_string(a,idcode);a.add(op(0x28,0x0a000085));a.jump(0x39,'end')
 get_stored(a,'operation_kind');a.add(op(0x72,extra_strings['dispatching'])+op(0x28,0x0a000085));a.jump(0x39,'unlock')
 set_stored(a,'operation_kind','quota_wait')
 get_stored(a,'quota_before');remaining(a);a.add(op(0x8c,0x01000183)+op(0x6f,0x0a0000ec)+op(0x28,0x0a000085));a.jump(0x3a,'end')
 a.mark('unlock');set_stored(a,'operation_epoch','empty');set_stored(a,'operation_kind','empty');a.mark('end');return a.finish()
def quota_ack():
 a=IL();get_stored(a,'operation_kind');a.add(op(0x72,extra_strings['quota_wait'])+op(0x28,0x0a000085));a.jump(0x39,'end')
 get_stored(a,'quota_before');remaining(a);a.add(op(0x8c,0x01000183)+op(0x6f,0x0a0000ec)+op(0x28,0x0a000085));a.jump(0x3a,'end')
 set_stored(a,'operation_epoch','empty');set_stored(a,'operation_kind','empty');a.mark('end');return a.finish()

def reserve_for_refresh(a):
 exists(a,131072);a.jump(0x39,'reserve_refresh_done')
 a.add(op(0x28,0x0a000647)+op(0x7b,0x4003af3));a.jump(0x39,'end');quota_guard(a);busy_operation(a);a.mark('reserve_refresh_done')
def task_id():return b'\x09'+op(0x6f,0x060027e7)
def auto_operations():
 a=IL();exists(a,131072);a.jump(0x39,'end');top_is_self(a);dispatch_native_guard32(a)
 a.add(op(0x28,0x0a000647)+op(0x7b,0x4003af3));a.jump(0x39,'end');quota_guard(a);busy_operation(a)
 a.add(b'\x02'+op(0x7b,0x4004472));a.jump(0x3a,'end')
 a.add(op(0x28,0x0a000647)+op(0x7b,0x4003af3)+op(0x6f,0x060027fe)+b'\x0a\x06');a.jump(0x39,'end')
 # Three passes: completed first, then running (only above 10), then unassigned scrolls.
 a.add(b'\x18\x0b');a.mark('pass');a.add(b'\x07\x17');a.jump(0x40,'enumerate');remaining(a);a.add(b'\x1f\x0a');a.jump(0x3f,'pass_end')
 a.mark('enumerate');a.add(b'\x06'+op(0x6f,0x0a000648)+b'\x0c');a.jump(0x38,'next')
 a.mark('task');a.add(b'\x12\x02'+op(0x28,0x0a000649)+b'\x0d\x09');a.jump(0x39,'next')
 a.add(b'\x09'+op(0x6f,0x060027eb)+b'\x07');a.jump(0x40,'next');a.add(b'\x07');a.jump(0x3a,'selected');dispatch_config(a);a.jump(0x39,'next');dispatch_config(a);a.add(op(0x7b,0x040002df));a.jump(0x39,'next');dispatch_config(a);a.add(op(0x7b,0x040002df)+b'\x8e\x69\x16');a.jump(0x3e,'next')
 dispatch_config(a);a.add(op(0x7b,0x040002df)+b'\x16\x94\x20'+struct.pack('<i',40011));a.jump(0x3b,'selected')
 a.mark('next');a.add(b'\x12\x02'+op(0x28,0x0a00064a));a.jump(0x3a,'task')
 a.add(b'\x12\x02\xfe\x16'+struct.pack('<I',0x1b0005aa)+op(0x6f,0x0a000019));a.mark('pass_end');a.add(b'\x07\x17\x59\x0b\x07\x16');a.jump(0x3c,'pass');a.jump(0x38,'end')
 a.mark('selected');a.add(b'\x12\x02\xfe\x16'+struct.pack('<I',0x1b0005aa)+op(0x6f,0x0a000019)+b'\x07\x18');a.jump(0x40,'open')
 mark_operation(a,task_id(),'request');a.add(op(0x28,0x0a000480)+task_id()+op(0x6f,0x06004fa6));a.jump(0x38,'end')
 a.mark('open');mark_operation(a,task_id(),'opening');a.add(op(0x28,0x0a000480)+b'\x09'+op(0x6f,0x06004fb1));a.mark('end');return a.finish()
def team_id():return b'\x02'+op(0x7b,0x4004468)+op(0x6f,0x060027e7)
def speed_price(a):
 a.add(b'\x02'+op(0x7b,0x4004468)+op(0x6f,0x060027ed)+b'\x76\x6b');dispatch_base(a);a.add(op(0x7b,0x040002e8)+b'\x6b\x5b');dispatch_base(a);a.add(op(0x7b,0x040002e9)+b'\x6b\x58\x6c'+op(0x28,0x0a0006d8)+b'\x69\x6a')
def team_operation():
 a=IL();exists(a,131072);a.jump(0x39,'end');top_is_self(a);dispatch_native_guard32(a)
 for f in [0x4004468,0x4004469]:a.add(b'\x02'+op(0x7b,f));a.jump(0x39,'end')
 a.add(op(0x28,0x0a000647)+op(0x7b,0x4003af3));a.jump(0x39,'end');quota_guard(a);busy_operation(a)
 a.add(b'\x02'+op(0x7b,0x4004468)+op(0x6f,0x060027eb));a.jump(0x3a,'running')
 a.add(b'\x02'+op(0x7b,0x4004469)+op(0x7b,0x040002df));a.jump(0x39,'end')
 a.add(b'\x02'+op(0x7b,0x4004469)+op(0x7b,0x040002df)+b'\x8e\x69\x16');a.jump(0x3e,'end')
 a.add(b'\x02'+op(0x7b,0x4004469)+op(0x7b,0x040002df)+b'\x16\x94\x20'+struct.pack('<i',40011));a.jump(0x40,'end')
 a.mark('running');a.add(b'\x02'+op(0x7b,0x4004468)+op(0x6f,0x060027eb));a.jump(0x39,'select')
 a.add(b'\x02'+op(0x7b,0x4004468)+op(0x6f,0x060027eb)+b'\x17');a.jump(0x40,'end');remaining(a);a.add(b'\x1f\x0a');a.jump(0x3f,'end')
 a.add(b'\x02'+op(0x7b,0x4004468)+op(0x6f,0x060027ed)+b'\x16');a.jump(0x3e,'end')
 dispatch_base(a);a.jump(0x39,'end');dispatch_base(a);a.add(op(0x7b,0x040002e8)+b'\x16');a.jump(0x3e,'end')
 speed_price(a);a.add(b'\x16\x6a');a.jump(0x3e,'end');item_count(a,1001);speed_price(a);a.jump(0x3f,'end')
 mark_operation(a,team_id(),'request');a.add(b'\x02\x14\x14'+op(0x28,0x06006d8e)+b'\x2a')
 a.mark('select')
 for count in [False,True]:
  a.add(op(0x28,0x0a000480)+b'\x02'+op(0x7b,0x4004469)+op(0x6f,0x06004fa9))
  if count:a.add(op(0x6f,0x0a00063d)+b'\x16');a.jump(0x3e,'end')
  else:a.jump(0x39,'end')
 a.add(b'\x02\x14\x14'+op(0x28,0x06006d8c)+b'\x02'+op(0x28,0x06006d83));a.jump(0x39,'end')
 a.add(op(0x72,extra_strings['quota_before']));remaining(a);a.add(op(0x8c,0x01000183)+op(0x6f,0x0a0000ec)+op(0x28,0x06004ec1))
 mark_operation(a,team_id(),'dispatching');a.add(b'\x02\x14\x14'+op(0x28,0x06006d8d)+b'\x2a');a.mark('end')
 return a.finish()
def team_timer_before():
 a=IL();a.add(team_operation()+b'\x02'+op(0x7b,0x4004468));a.jump(0x39,'stop')
 a.add(b'\x02'+op(0x7b,0x4004468)+op(0x6f,0x060027eb)+b'\x17');a.jump(0x3b,'end');a.mark('stop');a.add(b'\x2a');a.mark('end');return a.finish()
def team_kick():
 a=IL();exists(a,131072);a.jump(0x39,'end');a.add(close_later(method=0x06006d9d));a.mark('end');return a.finish()
# Always attach the 1-second native observer to allow live toggling on an unstarted task.
c=patched(0xed9d0,[(0x295,0x2a3,b'')]);assert c[-1]==0x2a
methods.append((0xed9d0,131072,c[:-1]+acknowledge(team_id(),opening=True)+team_kick()+b'\x2a',0))
methods.append((0xee9e8,131072,code(0xee9e8),0))
for rva in [0x73f6c,0x73fec,0x44d31,0x5cbe8]:methods.append((rva,131072,code(rva),0))

# V11: single in-flight operation per owned-inventory feature. Rearming uses a root epoch flag.
def inventory_epoch(a,bit,prefix):
 exists(a,bit);a.jump(0x39,prefix+'alt');a.add(op(0x72,extra_strings['yes']));a.jump(0x38,prefix+'done');a.mark(prefix+'alt');a.add(op(0x72,extra_strings['alternate']));a.mark(prefix+'done')
def inventory_busy(a,key,bit):
 get_stored(a,key);inventory_epoch(a,bit,'inventory_busy_');a.add(op(0x28,0x0a000085));a.jump(0x3a,'end')
def inventory_start(key,bit,flag):
 a=IL();exists(a,flag);a.jump(0x39,'end');a.add(op(0x72,extra_strings[key]));inventory_epoch(a,bit,'start_');a.add(op(0x28,0x06004ec1));a.mark('end');return a.finish()
def schedule(a,target,method):
 a.add(b'\x17\x6a'+target+b'\xfe\x06'+struct.pack('<I',method)+op(0x73,0x0a0000ab)+op(0x28,0x06004eee)+b'\x26')
def box_ready():
 a=IL();exists(a,512);a.jump(0x39,'end');set_stored(a,'box_pending','empty');schedule(a,b'\x02',0x060064f4);a.mark('end');return a.finish()
def summon_ready(ten=False):
 a=IL();exists(a,1024);a.jump(0x39,'end')
 if ten:log(a,'SUMMON_TEN_READY')
 else:a.add(b'\x02'+op(0x7b,0x4004766)+op(0x7b,0x4003ce9)+b'\x18');a.jump(0x40,'end')
 # Get the still-open caller; do not reopen a summon page the user left.
 target=b'\x14'+op(0x28,0x2b000348)
 set_stored(a,'summon_pending','empty');a.add(target+b'\x14'+op(0x28,0x0a000051));a.jump(0x3a,'end')
 a.add(op(0x28,0x0a0000b6)+b'\x17'+op(0x7d,0x4003aa7));schedule(a,target,0x06007717);a.mark('end');return a.finish()
for rva,flag in [(0x90f88,512),(0x93627,512),(0x14c150,1024),(0x14b082,1024),(0x14ba06,1024),(0x14c5e1,1024),(0x921d8,0)]:methods.append((rva,flag,b'',0))
# V12: restore the earlier arena start-to-result shortcut, strictly gated to arena types.
fast=b'\x02'+op(0x7b,0x4004064)+op(0x6f,0x06005c82);fast+=br(0x39,0xc+len(fast),0x4e)
fast+=b'\x02'+op(0x7b,0x4004064)+b'\x18'+op(0x6f,0x06005c75)+b'\x02\x16'+op(0x28,0x06006367)+b'\x2a'
methods.append((0x8280c,16384,patched(0x8280c,[(0xc,0x4e,fast)]),0))
methods.append((0x17cff0,16384,code(0x17cff0,template),0))
# Multi-team reward effects also waited on a long visual; use the same native callback as standard arena.
methods.append((0x17d3d8,16384,patched(0x17d3d8,[(0x6f,0x74,br(0x38,0x6f,0x56))]),0))



# Resolve real native friend list types and the existing one-click callback.
friend_sig=p.net.mdtables.Field.rows[0x3bba-1].Signature.value[1:]
friend_refs={str(m.Name):0x0a000001+j for j,m in enumerate(p.net.mdtables.MemberRef.rows) if m.Class.table.name=='TypeSpec' and m.Class.row.Signature.value==friend_sig}
FRIEND_ITEM=friend_refs['get_Item'];FRIEND_COUNT=friend_refs['get_Count']
ib=body(0x96968);seen=False
for ins in ib.instructions:
 if ins.opcode.name=='ldstr' and p.net.user_strings.get(ins.operand.value&0xffffff).value=='Btn_get':seen=True
 if seen and ins.opcode.name=='ldftn':friend_token=ins.operand.value;break
owner=next(t for t in p.net.mdtables.TypeDef.rows if any(m.row_index==(friend_token&0xffffff) for m in t.MethodList));fc=next(0x06000000+m.row_index for m in owner.MethodList if str(m.row.Name)=='.ctor');fm=p.net.mdtables.MethodDef.rows[(friend_token&0xffffff)-1]
FRIEND_SEND=op(0x73,fc)+b'\x14\x14'+op(0x28,friend_token)
def handler14(suffix):
 ts=[t for t in p.net.mdtables.TypeDef.rows if str(t.TypeName).startswith('Handler') and str(t.TypeName).endswith(suffix)];assert len(ts)==1,(suffix,len(ts));return next(m.row.Rva for m in ts[0].MethodList if str(m.row.Name)=='Run')
def opcode14(ctor):return int(str(next(t for t in p.net.mdtables.TypeDef.rows if any(0x06000000+m.row_index==ctor for m in t.MethodList)).TypeName).rsplit('_',1)[1])
fctors=[i.operand.value for i in body(fm.Rva).instructions if i.opcode.name=='newobj' and i.operand.value>>24==6];freq=next(c for c in fctors if str(next(t for t in p.net.mdtables.TypeDef.rows if any(0x06000000+m.row_index==c for m in t.MethodList)).TypeName).startswith('C2M_'))
DAILY14_ACKS={handler14('33007'):'quick_data',handler14('33009'):'quick_paid',handler14('33028'):'quick_ad',handler14('33003'):'afk_data',handler14('33005'):'afk',handler14(str(opcode14(0x06002445)+1)):'friend_data',handler14(str(opcode14(freq)+1)):'friend'}
# Resolve the native singleton immediately preceding OpenFriendWindow in its real callback.
needle=op(0x6f,0x0600501d);site=original.index(needle)
assert original[site-5]==0x28
FRIEND_CONTROLLER=struct.unpack_from('<I',original,site-4)[0]
assert FRIEND_CONTROLLER is not None
exec((root/'tools/daily_runtime.py').read_text(),globals())
CONTAINS16=next(0x0a000001+j for j,m in enumerate(p.net.mdtables.MemberRef.rows) if str(m.Name)=='Contains' and m.Class.table.name=='TypeRef' and str(m.Class.row.TypeName)=='String' and m.Signature.value==bytes.fromhex('2001020e'))
exec((root/'tools/daily_extras.py').read_text(),globals())
exec((root/'tools/shop51.py').read_text(),globals())
exec((root/'tools/daily_manor.py').read_text(),globals())
exec((root/'tools/fast_runtime18.py').read_text(),globals())
exec((root/'tools/adventure_runtime18.py').read_text(),globals())
exec((root/'tools/daily_runtime19.py').read_text(),globals())
exec((root/'tools/daily_runtime20.py').read_text(),globals())
exec((root/'tools/quiet_runtime21.py').read_text(),globals())
exec((root/'tools/presentation22.py').read_text(),globals())
exec((root/'tools/power_runtime23.py').read_text(),globals())
exec((root/'tools/dispatch_daily23.py').read_text(),globals())
exec((root/'tools/activity_runtime25.py').read_text(),globals())
exec((root/'tools/ads_runtime26.py').read_text(),globals())
exec((root/'tools/continuous27.py').read_text(),globals())
exec((root/'tools/reconcile28.py').read_text(),globals())
exec((root/'tools/ledger30.py').read_text(),globals())
exec((root/'tools/phantom31.py').read_text(),globals())
exec((root/'tools/latency32.py').read_text(),globals())
exec((root/'tools/stability34.py').read_text(),globals())
exec((root/'tools/dispatch_mine36.py').read_text(),globals())
exec((root/'tools/mine_team38.py').read_text(),globals())
exec((root/'tools/arena39.py').read_text(),globals())
exec((root/'tools/mine_native41.py').read_text(),globals())
exec((root/'tools/mine_ui43.py').read_text(),globals())
exec((root/'tools/result_shop45.py').read_text(),globals())
exec((root/'tools/manor46.py').read_text(),globals())
exec((root/'tools/serial47.py').read_text(),globals())
exec((root/'tools/mine_background78.py').read_text(),globals())
exec((root/'tools/background79.py').read_text(),globals())
exec((root/'tools/ore49.py').read_text(),globals())
exec((root/'tools/ore48.py').read_text(),globals())
exec((root/'tools/refine49.py').read_text(),globals())
exec((root/'tools/calibration50.py').read_text(),globals())
exec((root/'tools/trace52.py').read_text(),globals())
exec((root/'tools/record53.py').read_text(),globals())
exec((root/'tools/bargain55.py').read_text(),globals())
exec((root/'tools/daily_fixes60.py').read_text(),globals())
exec((root/'tools/mine_interlock63.py').read_text(),globals())
exec((root/'tools/scheduler67.py').read_text(),globals())
exec((root/'tools/ad_rewards68.py').read_text(),globals())
exec((root/'tools/mine_speed74.py').read_text(),globals())
exec((root/'tools/scheduler80.py').read_text(),globals())
exec((root/'tools/scheduler81.py').read_text(),globals())
exec((root/'tools/scheduler82.py').read_text(),globals())
exec((root/'tools/red82.py').read_text(),globals())
exec((root/'tools/repairs83.py').read_text(),globals())
exec((root/'tools/mine_progress84.py').read_text(),globals())
exec((root/'tools/mine_audit85.py').read_text(),globals())
exec((root/'tools/mine_roster86.py').read_text(),globals())
exec((root/'tools/red87.py').read_text(),globals())
exec((root/'tools/trial_wait89.py').read_text(),globals())
exec((root/'tools/wallet93.py').read_text(),globals())
exec((root/'tools/treasure98.py').read_text(),globals())
exec((root/'tools/repairs102.py').read_text(),globals())
methods.append((0x3d0c9,0,code(0x3d0c9),0))
for opcode,kind in ACK19.items():DAILY14_ACKS[handler14(str(opcode))]=kind
for opcode,kind in ACK18.items():DAILY14_ACKS[handler14(str(opcode))]=kind
for opcode,kind in ACK17.items():DAILY14_ACKS[handler14(str(opcode))]=kind
for opcode,kind in EXTRA16_ACK.items():DAILY14_ACKS[handler14(str(opcode))]=kind
for opcode,kind in ACK20.items():DAILY14_ACKS[handler14(str(opcode))]=kind
for opcode,kind in ACK23.items():DAILY14_ACKS[handler14(str(opcode))]=kind
for opcode,kind in ACK27.items():DAILY14_ACKS[handler14(str(opcode))]=kind
DAILY14_HOOKS=set(DAILY14_ACKS)
for rv in DAILY14_HOOKS:
 if not any(x[0]==rv for x in methods):methods.append((rv,262144,background_reply(rv),0))
for j,(rv,bit,c,shift) in enumerate(methods):
 if rv==handler14('35803'):methods[j]=(rv,262144,background_reply(rv),shift)
exec((root/'tools/red_runtime20.py').read_text(),globals())
# Activity observers use an Int32 loop local even when their native handlers have none.
ACTIVITY_LOCALS35={handler14('34205'),handler14('34236'),MINE_REPLY78}
INT32_LOCAL35=next(0x11000001+j for j,sig in enumerate(p.net.mdtables.StandAloneSig.rows) if sig.Signature.value==b'\x07\x01\x08')
def validate_locals35(raw,tag):
 generated=read_method_body_from_bytes(bytes(raw));token=generated.local_var_sig_tok.value if generated.local_var_sig_tok else 0
 sig=locals_bytes81 if token==AD81_LOCAL_SIG else p.net.mdtables.StandAloneSig.rows[(token&0xffffff)-1].Signature.value if token else b''
 count=(sig[1] if sig[1]<128 else ((sig[1]&63)<<8)|sig[2]) if sig else 0
 for instruction in generated.instructions:
  name=instruction.opcode.name
  if name.startswith(('ldloc','stloc')):
   index=int(name[-1]) if name[-1].isdigit() else instruction.operand.index
   assert index<count,('invalid local',hex(tag),hex(instruction.offset),name,index,count)
for rva,bit,changed,extra_shift in methods:
 if rva==0x91b88:changed=op(0x28,0x0a00135d)+b'\x02'+op(0x7b,0x40041c3)+b'\x02'+op(0x7b,0x40041c4)+b'\x18\x94'+op(0x6f,0x060050e7)+b'\x2a';extra_shift=0
 if rva==0xef80b:changed=code(rva)[:-1]+auto_operations()+auto_dispatch()+b'\x2a'
 if rva==0x90f88:changed=code(rva)[:-1]+auto_box()+b'\x2a'
 if rva==0x93627:changed=code(rva)[:-1]+box_ready()+b'\x2a'
 if rva==0x14c150:changed=code(rva)[:-1]+auto_summon()+b'\x2a'
 if rva==0x14b082:changed=code(rva)[:-1]+summon_ready()+b'\x2a'
 if rva==0x5cbe8:changed=code(rva)[:-1]+quota_ack()+b'\x2a'
 if rva==0x73f6c:changed=code(rva)[:-1]+acknowledge(b'\x03'+op(0x6f,0x060027e7),nullable=True)+b'\x2a'
 if rva==0x14ba06:changed=code(rva)[:-1]+summon_ready(ten=True)+b'\x2a'
 if rva in [0x14c5e1,0x921d8]:changed=code(rva)
 if rva==0x18f010:changed=tower_win_changed()
 b=body(rva);orig=code(rva);orig_eh32=None
 if rva in DISPATCH32_EVENTS:orig,orig_eh32=relocate_reply18(orig,b,dispatch_after32(rva)+pump18())
 gate=gate_code(rva,bit,len(orig));before=direct_prefix() if rva==0x8f0fc else (main_trace(rva) if rva in [0x8280c,0x17cff0] else b'');before+=tower_trace(rva) if rva in [0x45448,0x81c04,0x8280c] else b'';before+=(auto_box()+auto_tower()) if rva==0x8f0fc else (auto_summon() if rva==0x14c0c0 else b'')
 before+=(auto_operations()+auto_dispatch()) if rva==0xef814 else b''
 if rva in {handler14(str(v)) for v in OBS17}:before+=observe17(next(v for v in OBS17 if handler14(str(v))==rva))
 if rva in DAILY14_ACKS:before+=resume_reply27(rva)
 if rva in DAILY14_ACKS:before+=activity_quarantine34(rva)
 if rva in DAILY14_ACKS:before+=owned19(rva,DAILY14_ACKS[rva])
 if rva in DAILY14_ACKS:before+=mine_friends_audit34(rva)+mine_audit24(rva)+observe19(rva)+observe20(rva)
 if rva in DAILY14_ACKS:before+=observe18(next((v for v in OBS18 if handler14(str(v))==rva),0))
 if rva in DAILY14_ACKS:before+=way_audit28(rva)+observe_ads26(rva)+ack_ads26(rva)+observe_act27(rva)+ack27(rva)
 if rva in DAILY14_ACKS:before+=(ack20(DAILY14_ACKS[rva]) if rva in ACK20_RVAS else ack23(rva) if rva in ACK23_RVAS else ack19(rva,DAILY14_ACKS[rva]))
 if rva in DAILY14_ACKS and rva not in ACK19_RVAS and rva not in ACK20_RVAS and rva not in ACK23_RVAS and rva not in ACK27_RVAS and rva!=handler14('38102'):before+=(ack18(DAILY14_ACKS[rva]) if DAILY14_ACKS[rva] in ACK18.values() else ack17(DAILY14_ACKS[rva]) if DAILY14_ACKS[rva] in ACK17.values() else ack16(DAILY14_ACKS[rva]) if DAILY14_ACKS[rva] in EXTRA16_ACK.values() else ack14(DAILY14_ACKS[rva]))
 if rva in DAILY14_ACKS:before+=commit_reply18()+mine_late24(rva);changed,changed_eh18=relocate_reply18(changed,b,dispatch_after32(rva)+pump18())
 if rva==handler14('35803'):before+=dispatch_ui23()
 if rva in DAILY14_ACKS:before+=activity_ui25(rva)+quiet_reply27(rva)+finish_reply27()
 before+=progress82(rva)
 before+=mine_before41(rva)+mine_background78(rva)+background79(rva)
 if rva==0x65d34:before+=ore_reply48()
 before+=refine_before49(rva)
 if rva==0x7ccc8:before+=ore_warning49()
 if rva==ORE49_SEND_RVA:before+=ore_manual49()
 if rva in ORE49_INPUT_RVAS:before+=ore_input49()
 if rva==CAL50_RVA:before+=calibration_border50()
 before+=arena_before39(rva)
 before+=dispatch_owned32(rva)
 before+=manual_setter25(rva)+manual27(rva)
 if rva==0x45400:before+=tower_manual26()
 if rva==handler14('33202'):before+=tower_ui26()
 if rva==0x3d0c9:before+=auto_ad_exchange18()
 if rva==0x7f6e4:before+=red19()
 if rva==0x43dc8:before+=chain_window21()
 if rva==0x44ce7:before+=dispatch_manual23()
 if rva==0x3b92c:before+=block_red22()
 if rva==0xd9998:before+=close_chain22()
 if rva==0x4b520:before+=main_request21()
 if rva==0x64cd8:before+=main_ack21()
 if rva in [0x41d53,0xc2b98]:before+=manual_activity21(rva)
 if rva in [0x91b88,0x93627]:before+=inventory_start('box_pending',513,512)
 if rva==0x14c5e1:before+=inventory_start('summon_pending',1025,1024)
 if rva==0x14c150:
  a=IL();a.add(b'\x02\x14'+op(0x28,0x0a000051));a.jump(0x39,'end');a.add(b'\x2a');a.mark('end');before+=a.finish()
 if rva==0x921d8:
  # A reentrancy marker is not durable task state. Never inherit one from
  # the previous process/scene; preserve every pending request and ledger.
  a=IL();save14(a,'scheduler_busy52',b'\x16');log(a,'RUNTIME12_LOADED');before+=a.finish()
 if rva in [0xccddf,0x124c84]:
  a=IL();exists(a,16384);a.jump(0x39,'end');log(a,'ARENA_START');a.mark('end');before+=a.finish()
 if rva==0xee9e8:before+=team_timer_before()
 if rva==0x73fec:before+=acknowledge(b'\x03')
 if rva==0x44d31:
  a=IL();exists(a,131072);a.jump(0x39,'end');mark_operation(a,b'\x03','request');a.mark('end');before+=a.finish()
 audit85,eh85=safe_mine_audit85(rva);before=audit85+before
 prefix_eh=list(eh85)
 if rva==0x8f0fc:
  core=mining_core74(daily14());prefix=bytearray();prefix_eh=[]
  def protected15(c,handler=None):
   start=len(prefix);handler=handler if handler is not None else op(0x6f,0x0a0000ec)+op(0x72,extra_strings['d14_error'])+op(0x28,0x0a0001cf)+op(0x28,0x0a000052)
   end=start+len(c)+5+len(handler)+5
   prefix.extend(c+br(0xdd,start+len(c),end)+handler+br(0xdd,start+len(c)+5+len(handler),end))
   prefix_eh.append((0,start,len(c)+5,start+len(c)+5,len(handler)+5,0x01000029))
  # Optional telemetry must never abort daily actions or native timer work.
  protected15(presentation22())
  core_start22=len(prefix)
  # Reentrant calls skip the entire ownership region, including its finally.
  # Otherwise an inner call could clear the outer scheduler's busy marker.
  guard72=IL();num14(guard72,'scheduler_busy52');prefix.extend(guard72.finish())
  skip72=len(prefix);prefix.extend(b'\x3a\0\0\0\0');owned_start72=len(prefix)
  acquire72=IL();save14(acquire72,'scheduler_busy52',b'\x17');prefix.extend(acquire72.finish())
  protected15(core,core_error46()+dispatch_recover32())
  cleanup72=IL();save14(cleanup72,'scheduler_busy52',b'\x16');cleanup72.add(b'\xdc');cleanup72=cleanup72.finish()
  leave72=len(prefix);finally72=leave72+5;after72=finally72+len(cleanup72)
  prefix.extend(br(0xdd,leave72,after72)+cleanup72)
  prefix[skip72:skip72+5]=br(0x3a,skip72,after72)
  prefix_eh.append((2,owned_start72,finally72-owned_start72,finally72,len(cleanup72),0))
  protected15(mine_queue74())
  protected15(flush20())
  protected15(decisions28())
  protected15(wallet_export93())
  fast_exit=IL();num14(fast_exit,'fast_only');fast_exit.jump(0x39,'normal');save14(fast_exit,'fast_only',b'\x16');fast_exit.add(b'\x2a');fast_exit.mark('normal');prefix.extend(fast_exit.finish())
  probe=IL();probe.add(s14('hook_path'));exists(probe,262144);probe.jump(0x39,'off');probe.add(s14('hook_on'));probe.jump(0x38,'write');probe.mark('off');probe.add(s14('hook_off'));probe.mark('write');probe.add(op(0x28,write_token));protected15(probe.finish())
  status=IL();exists(status,262144);status.jump(0x39,'end');write14(status,s14('stage')+op(0x28,0x06004ec0));status.mark('end');protected15(status.finish())
  before=bytes(prefix)+before

 if rva==WALLET_RVA93:
  wallet=wallet_update93();end=len(wallet)+11
  before=wallet+br(0xdd,len(wallet),end)+b'\x26'+br(0xdd,len(wallet)+6,end)+before
  prefix_eh.append((0,0,len(wallet)+5,len(wallet)+5,6,0x01000029))

 if rva in TREASURE98_RVAS:
  probe98=treasure_export98(rva==0xbf424);end98=len(probe98)+11
  safe98=probe98+br(0xdd,len(probe98),end98)+b'\x26'+br(0xdd,len(probe98)+6,end98)
  prefix_eh=[(k,ts+len(safe98),tl,hs+len(safe98),hl,ct+len(safe98) if k==1 else ct) for k,ts,tl,hs,hl,ct in prefix_eh]
  prefix_eh.append((0,0,len(probe98)+5,len(probe98)+5,6,0x01000029));before=safe98+before

 if rva in TRACE52:
  trace52=trace_ui52(rva);n52=len(trace52)+12
  safe52=trace52+br(0xdd,len(trace52),n52)+b'\x26'+br(0xdd,len(trace52)+6,n52)+b'\x00'
  prefix_eh=[(k,ts+len(safe52),tl,hs+len(safe52),hl,ct+len(safe52) if k==1 else ct) for k,ts,tl,hs,hl,ct in prefix_eh]
  prefix_eh.append((0,0,len(trace52)+5,len(trace52)+5,6,0x01000029));before=safe52+before
 # gate's relative true-branch crosses exactly the original method's code.
 newcode=before+gate+orig+changed;eh=list(prefix_eh)
 for delta in [len(before)+len(gate),len(before)+len(gate)+len(orig)+extra_shift]:
  if orig_eh32 is not None and delta==len(before)+len(gate):
   eh.extend((k,ts+delta,tl,hs+delta,hl,ct+delta if k==1 else ct) for k,ts,tl,hs,hl,ct in orig_eh32);continue
  if rva in RPC42_EH and delta==len(before)+len(gate)+len(orig)+extra_shift:
   eh.extend((k,ts+delta,tl,hs+delta,hl,ct+delta if k==1 else ct) for k,ts,tl,hs,hl,ct in RPC42_EH[rva]);continue
  if rva in RED20_EH and delta==len(before)+len(gate)+len(orig)+extra_shift:
   eh.extend((k,ts+delta,tl,hs+delta,hl,ct+delta if k==1 else ct) for k,ts,tl,hs,hl,ct in RED20_EH[rva]);continue
  if rva in DAILY14_ACKS and delta==len(before)+len(gate)+len(orig)+extra_shift:
   eh.extend((k,ts+delta,tl,hs+delta,hl,ct+delta if k==1 else ct) for k,ts,tl,hs,hl,ct in changed_eh18);continue
  for e in b.exception_handlers:
   eh.append((e.exception_type,e.try_start+delta,e.try_end-e.try_start,e.handler_start+delta,e.handler_end-e.handler_start,(e.filter_start+delta) if e.exception_type==1 else (e.catch_type.value if e.catch_type else 0)))
 local_sig35=AD81_LOCAL_SIG if rva==0x8f0fc else INT32_LOCAL35 if rva in ACTIVITY_LOCALS35 else (body(0x8f0fc).local_var_sig_tok.value if rva==handler14('38478') else body(0xef814).local_var_sig_tok.value if rva==0xef80b else b.local_var_sig_tok.value if b.local_var_sig_tok else 0)
 flags=3|0x3000|(0x10 if b.flags.InitLocals or rva in ACTIVITY_LOCALS35 else 0)|(8 if eh else 0);raw=bytearray(struct.pack('<HHII',flags,max(b.max_stack,12),len(newcode),local_sig35))+newcode
 if eh:
  raw+=b'\0'*((-len(raw))%4);size=4+24*len(eh);raw+=bytes([0x41,size&255,(size>>8)&255,(size>>16)&255])
  for e in eh:raw+=struct.pack('<6I',*e)
 validate_locals35(raw,rva)
 payload+=b'\0'*((-len(payload))%4);nrva=baserva+len(payload)
 row=next(x for x in p.net.mdtables.MethodDef.rows if x.Rva==rva);ro=row.struct.get_file_offset()-metaoff+MD_SHIFT34;struct.pack_into('<I',meta,ro,nrva);payload+=raw;info.append({'original_rva':rva,'new_rva':nrva,'flag':bit,'code_size':len(newcode),'before':len(before),'daily_prefix_size':after72+(len(safe52) if rva in TRACE52 else 0) if rva==0x8f0fc else 0,'original_start':len(before)+len(gate),'changed_start':len(before)+len(gate)+len(orig)})
if info:
 core83=next(z for z in info if z['original_rva']==0x8f0fc)
 core_payload83=core83['new_rva']-baserva
 raw83=read_method_body_from_bytes(bytes(payload[core_payload83:]))
 sweep_at83=raw83.raw_bytes[raw83.header_size:raw83.header_size+raw83.code_size].find(SWEEP83_CODE)
 assert sweep_at83>=0
 SWEEP83_SEGMENT.update(start=sweep_at83,length=len(SWEEP83_CODE))
payload+=b'\0'*((-len(payload))%4);pump_rva34=baserva+len(payload);pump_body34=build_pump34();validate_locals35(pump_body34,PUMP34_TOKEN);struct.pack_into('<I',meta,MD_CUT34,pump_rva34);payload+=pump_body34
payload+=b'\0'*((-len(payload))%4);record_rva53=baserva+len(payload);record_body53=build_record53();validate_locals35(record_body53,RECORD53_TOKEN);struct.pack_into('<I',meta,MD_CUT34+md.rows[-1].struct.sizeof(),record_rva53);payload+=record_body53
payload+=b'\0'*((-len(payload))%4);newmeta=baserva+len(payload);payload+=meta;out+=payload
align=p.OPTIONAL_HEADER.FileAlignment;out+=b'\0'*((-len(out))%align);vs=len(out)-last.PointerToRawData
for field,val in [('Misc_VirtualSize',vs),('SizeOfRawData',vs),('Characteristics',0x60000020)]:struct.pack_into('<I',out,last.get_field_absolute_offset(field),val)
struct.pack_into('<I',out,p.OPTIONAL_HEADER.get_field_absolute_offset('SizeOfImage'),((last.VirtualAddress+vs+p.OPTIONAL_HEADER.SectionAlignment-1)//p.OPTIONAL_HEADER.SectionAlignment)*p.OPTIONAL_HEADER.SectionAlignment)
struct.pack_into('<II',out,p.net.struct.get_field_absolute_offset('MetaDataRva'),newmeta,len(meta))
(root/'build/runtime.dll').write_bytes(out);encin=bytes(out)+struct.pack('<I',len(out));buf=ctypes.create_string_buffer(encin,len(encin));
runtime_crypto_key61=ctypes.create_string_buffer(b'Carryu998877123'.ljust(16,b'\0'),16)
assert runtime_crypto_key61.raw==b'Carryu998877123'.ljust(16,b'\0')
static.encode(buf,len(encin)//4,runtime_crypto_key61)
verification_buf61=ctypes.create_string_buffer(buf.raw,len(buf.raw));verification_key61=ctypes.create_string_buffer(b'Carryu998877123'.ljust(16,b'\0'),16)
static.decode(verification_buf61,len(buf.raw)//4,verification_key61)
assert verification_buf61.raw==encin,'Final game resource cannot be decoded with the game key'
assert verification_buf61.raw[:2]==b'MZ'
(root/'assets/runtime.bytes').write_bytes(buf.raw)
previous_known78=json.loads((root/'runtime_manifest.json').read_text()).get('known',[])
history=previous_known78+[hashlib.sha256((root/'assets/original.bytes').read_bytes()).hexdigest()]+[json.loads(f.read_text())['runtime'] for f in sorted((root/'build').glob('runtime_manifest_v*.json'))]
manifest={'original':hashlib.sha256((root/'assets/original.bytes').read_bytes()).hexdigest(),'runtime':hashlib.sha256(buf.raw).hexdigest(),'known':list(dict.fromkeys([hashlib.sha256((root/'build/static_assets'/f'variant{i}.bytes').read_bytes()).hexdigest() for i in range(4)]+history)),'methods':info,'helpers':[{'token':PUMP34_TOKEN,'rva':pump_rva34,'name':'PixelHelper.DeferredDailyPump.Run'},{'token':RECORD53_TOKEN,'rva':record_rva53,'name':'PixelHelper.DeferredDailyPump.CaptureMineAction'}]}
manifest['mine_audit85']={'segments':AUDIT85_SEGMENTS,'read_only':True,'scope':'37307 send overloads and 37308 raw response','fixed':False}
manifest['red87']={'roots':RED87_ROOTS,'segment':RED87_SEGMENT,'mode':'all'}
manifest['repairs83']={'ad_config':AD83_CONFIG,'ad_cast':AD83_CAST,'ad_array':AD83_ARRAY,'ad_type':'CommonADExchangeConfig','ad_item_field':0x04000273,'render_rva':0x3b7ec,'red_ids':sorted(RED83_IDS),'sweep_components':RED83_COMPONENTS,'sweep_bindings':SWEEP83_BINDINGS,'sweep_segment':SWEEP83_SEGMENT}
manifest['collection69']={'toarray_token':AD69_TOARRAY,'resource_type':'ResourceTipsListConfig','access':'materialized array; ldlen/ldelem.ref; no IEnumerable list members'}
manifest['daily60']={'base':'stable-0.57','periodic_pump':False,'daily_fixes':True}
manifest['ore48']={'reply_rva':0x65d34,'tools':[0,1026,1028,1029],'feature':2097152,'visible_mine_only':True,'planner':'calibrated Java shortest-path plus bounded batch yield; per-map nonce'}
manifest['fertilizer73']={'small_first':True,'minimum_seconds':[1800,3600],'single_unit':True,'repeat':'fresh decreased deadline after ACK/query; no per-crop dose cap'}
manifest['scheduler72']={'startup_rva':0x921d8,'guard':'owned-only finally; no pending/ledger reset','real_stale_key':'egskip48_scheduler_busy52'}
manifest['refine71']={'config_token':RF71_CONFIG,'cast_token':RF71_CAST,'array_token':RF71_ARRAY,'target':'selected unlocked attribute >= calibrated SS; locks unchanged','manual_rva':0x9cd5c}
manifest['refine49']={'feature':4194304,'reply_rva':0x6b0e8,'timer_rva':0x98073,'serial':True,'stop_three_ss':True,'preserve_locks':True}
manifest['rpc42']=RPC42_MANIFEST
manifest['mine43']={'init_rva':0xf09fc,'init_segment':[len(native_init43),len(native_init43)+len(mine_init43())], 'timer_rva':0xf503f,'timer_segment':[len(prefix43),len(prefix43)+len(mine_relay43())]}
manifest['repairs102']={'pass_backoff_seconds': [60, 300, 900, 1800], 'pass_categories': [0, 101, 103, 104], 'summon_max_automatic_sends': 2, 'summon_empty_hero_reply_valid': True, 'summon_uncertain': 'fresh free-state/ticket query; never blindly resend', 'fertilizer_windows_seconds': [[1800, 2100], [3600, 3900]], 'reward_idle_seconds': 300, 'ready_reward_retry_seconds': 60, 'dispatch_budget_default': 0, 'dispatch_budget_choices': [0, 100, 300, 500, 1000], 'dispatch_budget_scope': 'daily automatic refresh/speed; fees reserved before request', 'red_fallback_scan_seconds': 10, 'animation_error_fixed': False, 'device_tested': False}
(root/'runtime_manifest.json').write_text(json.dumps(manifest,indent=2))
import re
version=re.search(r'versionCode="(\d+)"',(root/'AndroidManifest.xml').read_text()).group(1)
(root/'build'/('runtime_manifest_v'+version+'.json')).write_text(json.dumps(manifest,indent=2))
print('Runtime image',len(out),'gated methods',len(methods))
