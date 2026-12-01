# Main-thread asynchronous lanes. Only independent slow operations may be parked;
# their complete correlation context is retained until a matching response.
CTX27='pending sent recover expect_id expect_group expect_type last_action'.split()
PARK27={'mine_snatch','chain_data'}
ACK27={37312:'mine_collect27',35764:'guild_data27',35766:'guild_bargain27',35734:'guild_sign27'}
ACK27_RVAS={handler14(str(v)) for v in ACK27}
QUIET27={'cat_data':'cat_owner27','cat_reward':'cat_owner27','common_list':'god_owner27','god_data':'god_owner27','god_fight':'god_owner27'}
MANUAL27={p.net.mdtables.MethodDef.rows[(token&0xffffff)-1].Rva:owner for token,owner in [(0x06003b32,'cat_owner27'),(0x06003b46,'cat_owner27'),(0x06003b49,'cat_owner27'),(0x060033a6,'god_owner27'),(0x06003403,'god_owner27')]}
def copy27(a,source,target):a.add(s14(target));get14(a,source);a.add(op(0x28,0x06004ec1))
def quiet_action27(kind,action):
 if kind not in QUIET27:return action
 a=IL();save14(a,QUIET27[kind],now14());save14(a,'auto27',b'\x17');a.add(action);save14(a,'auto27',b'\x16');return a.finish()
def manual27(rv):
 if rv not in MANUAL27:return b''
 a=IL();num14(a,'auto27');a.jump(0x3a,'done');save14(a,MANUAL27[rv],b'\x16');a.mark('done');return a.finish()
def quiet_reply27(rv):
 group={handler14('39002'):'cat_owner27',handler14('39005'):'cat_owner27',handler14('38102'):'god_owner27',handler14('38110'):'god_owner27'}
 if rv not in group:return b''
 a=IL();exists(a,262144);a.jump(0x39,'done');num14(a,group[rv]);a.jump(0x39,'done');a.add(now14());num14(a,group[rv]);a.add(b'\x59'+i16(300));a.jump(0x3c,'done');save14(a,'reply_bg',b'\x17');a.mark('done');return a.finish()
def park_wait27(a):
 num14(a,'park27_sent');a.jump(0x39,'park_empty27');elapsed14(a,'park27_sent',15,'park_done27')
 # A timeout must neither count as success nor overwrite another pending task.
 eq14(a,'park27_pending','mine_snatch','park_mine_timeout27');wait30(a,'catalog',60);save14(a,'catalog_wait30',b'\x17');save14(a,'activity_due25',now14()+i16(120)+b'\x58');a.jump(0x38,'park_expire27')
 a.mark('park_mine_timeout27');save14(a,'mine_due27',b'\x16');save14(a,'mine_detail_ready',b'\x16');save14(a,'mine_retry_at',now14()+i16(30)+b'\x58');save14(a,'extra_phase',i16(6));save14(a,'mine_ready',b'\x16');main_log21(a,'mine_timeout24')
 a.mark('park_expire27');save14(a,'park27_sent',b'\x16');set14(a,'park27_pending','empty');a.jump(0x38,'park_done27')
 a.mark('park_empty27');a.mark('park_done27')

def resume_reply27(rv):
 kind=DAILY14_ACKS[rv]
 if kind not in PARK27:return b''
 a=IL();save14(a,'resume27',b'\x16');eq14(a,'park27_pending',kind,'match');a.jump(0x38,'done');a.mark('match')
 for key in CTX27:copy27(a,key,'resume27_'+key);copy27(a,'park27_'+key,key)
 save14(a,'resume27',b'\x17');a.mark('done');return a.finish()
def finish_reply27():
 a=IL();num14(a,'resume27');a.jump(0x39,'done');get14(a,'pending');a.add(op(0x28,0x0a000290));a.jump(0x39,'restore');set14(a,'park27_pending','empty');save14(a,'park27_sent',b'\x16')
 a.mark('restore')
 for key in CTX27:copy27(a,'resume27_'+key,key)
 save14(a,'resume27',b'\x16');a.mark('done');return a.finish()
def combat_guard27(a,done):
 manual_busy18(a,['EmbattleWindow','JJCEmbattleWindow','ArenaWindow','XWarBattleWindow'],done)
 eq14(a,'park27_pending','mine_snatch',done);a.add(op(0x28,0x0a0000bb)+op(0x7b,0x4003d4b));a.jump(0x3a,done);elapsed14(a,'main_flight',30,done)
def collect_mine27(a):
 # Exactly the native Pnl_mine click: positive state and absolute end <= now.
 # Do NOT use GiveUpTreasure (37309), or accelerate an unexpired mine.
 mine_manual28(a,'extra_done')
 fresh17(a,'mine_ready',15,'mine_collect_done27');a.add(MC19+op(0x6f,0x060060f2)+op(0x28,0x0a0003f1)+op(0x7b,0x4003f46));a.jump(0x40,'mine_collect_done27')
 base=MC19+op(0x6f,0x06006118);a.add(base);a.jump(0x39,'mine_collect_done27')
 for pos in [1,2,3]:
  q='mine_collect_next27_'+str(pos);a.add(base+i16(pos)+op(0x6f,0x0a0015fe));a.jump(0x39,q)
  item=base+i16(pos)+op(0x6f,0x0a001135);a.add(item);a.jump(0x39,q);a.add(item+op(0x6f,0x06002f5e));a.jump(0x39,q)
  a.add(now14()+b'\x6a'+item+op(0x6f,0x06002f5c));a.jump(0x44,q)
  stage19(a,6);req16(a,'mine_collect27',msg16(0x06002ff8,(0x06002ff1,item+op(0x6f,0x06002f5a)),(0x06002ff3,item+op(0x6f,0x06002f58)),(0x06002ff5,item+op(0x6f,0x06002f5e)),(0x06002ff7,i16(pos))),0,item+op(0x6f,0x06002f5a));a.mark(q)
 a.mark('mine_collect_done27')
def guild27(a):
 manual_busy18(a,['UnionWindow','UnionBargainWindow'],'guild_done27');guild=G17+op(0x6f,0x06005f14);a.add(guild);a.jump(0x39,'guild_done27')
 a.add(guild+op(0x6f,0x06002609));a.jump(0x39,'guild_bargain_check27');elapsed14(a,'guild_at27',60,'guild_done27');save14(a,'guild_at27',now14());req16(a,'guild_sign27',send14(0x060026ed),0)
 a.mark('guild_bargain_check27');skip30(a,'guild_bargain',done='guild_done27');a.add(now14());num14(a,'guild_due27');a.jump(0x3f,'guild_done27');num14(a,'guild_ready27');a.jump(0x39,'guild_query27');elapsed14(a,'guild_ready27',15,'guild_act27');a.jump(0x38,'guild_query27')
 a.mark('guild_act27');data=inst16('GuildBargainData');a.add(data+op(0x6f,0x06005ebf));a.jump(0x39,'guild_unclaimed30');complete30(a,'guild_bargain');a.jump(0x38,'guild_done27');a.mark('guild_unclaimed30');save14(a,'guild_ready27',b'\x16');save14(a,'guild_due27',now14()+i16(60)+b'\x58');req16(a,'guild_bargain27',msg16(0x060027c4,(0x060027c3,data+op(0x6f,0x06005ec5))),0)
 a.mark('guild_query27');save14(a,'guild_due27',now14()+i16(60)+b'\x58');req16(a,'guild_data27',send14(0x060027a5),0)
 a.mark('guild_done27')
def ack27(rv):
 if rv not in ACK27_RVAS:return b''
 kind=ACK27[next(k for k in ACK27 if handler14(str(k))==rv)];a=IL();exists(a,262144);a.jump(0x39,'done');eq14(a,'pending',kind,'match');a.jump(0x38,'done');a.mark('match')
 if kind in ACT_ACK27.values():return ack_act27(rv,kind)
 if kind=='guild_data27':
  save14(a,'service_turn',i16(5));save14(a,'guild_ready27',now14());save14(a,'guild_due27',b'\x16');a.add(b'\x04'+op(0x6f,0x060027b7));a.jump(0x39,'guild_available27');save14(a,'guild_due27',now14()+b'\x04'+op(0x6f,0x060027bb)+b'\x69\x58');a.mark('guild_available27')
 if kind=='guild_bargain27':save14(a,'guild_ready27',b'\x16')
 if kind=='mine_collect27':
  a.add(b'\x04'+op(0x6f,0x06002ff9));num14(a,'expect_id');a.jump(0x40,'done');save14(a,'mine_ready',b'\x16');save14(a,'mine_due27',b'\x16');save14(a,'extra_phase',i16(6))
 set14(a,'pending','empty');note14(a,'ready');a.mark('done');return a.finish()
for rv in MANUAL27:
 if not any(x[0]==rv for x in methods):methods.append((rv,0,code(rv),0))

exec((root/'tools/activity_claim27.py').read_text(),globals())
