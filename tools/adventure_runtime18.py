# v18 continuous adventure tasks; all requests retain original server validation.
D18=inst16('DailyTrialData');B18=inst16('BossBattleData');X18=inst16('XWarData');U18=inst16('SummonData');FB18=inst16('FubenData');FC18=inst16('FubenController')
LDIFF18=fl16(0x4003bd0);LACH18=gl16(0x060011c0);LTEAM18=gl16(0x06005cd3)
ACK18={37004:'daily_data',37006:'daily_sweep',31611:'advert',33702:'world_data',33704:'world_fight',33708:'world_sweep',38110:'god_fight',38112:'god_rank',38104:'god_ad',33905:'brave_data',33909:'brave_sweep',33502:'summon_data',33504:'summon_daily',38447:'fertilizer_data',33202:'tower_data'}
OBS18=set(ACK18)|{38102}
def type18(name):return 0x02000001+next(j for j,t in enumerate(p.net.mdtables.TypeDef.rows) if str(t.TypeName)==name)
def manual_busy18(a,names,skip):
 for name in names:
  if not any(str(t.TypeName)==name for t in p.net.mdtables.TypeDef.rows):continue
  a.add(op(0x28,0x06004edd)+op(0x75,type18(name)));a.jump(0x3a,skip)
def advance18(a,n):save14(a,'adventure_phase',i16(n))
def request18(a,kind,code,n,id=b'\x16'):
 serial_guard47(a,kind)
 
 if kind in {'world_fight','world_sweep','god_fight'}:combat_guard27(a,'adv_done')
 advance18(a,n);req16(a,kind,code,0,id)
def observe18(opcode):
 a=IL()
 if opcode in [33702,38102,33905,33502,38447]:save14(a,{33702:'world_ready',38102:'god_ready',33905:'brave_ready',33502:'summon_ready',38447:'fertilizer_ready'}[opcode],now14())
 if opcode==38447:
  for k,getter in [('fertilizer_ad',0x060036cf),('fertilizer_left',0x060036d1),('fertilizer_cd',0x060036d7)]:save14(a,k,b'\x04'+op(0x6f,getter)+b'\x69')
 if opcode==33202:
  save14(a,'tower_ready26',now14());save14(a,'tower_ad',b'\x04'+op(0x6f,0x06000f34));save14(a,'tower_left',b'\x04'+op(0x6f,0x06000f30))
 return a.finish()
def ack18(kind):
 a=IL();exists(a,262144);a.jump(0x39,'end');eq14(a,'pending',kind,'matched');a.jump(0x38,'end');a.mark('matched')
 getters={'daily_data':0x06002e3f,'daily_sweep':0x06002e63,'advert':0x06000958,'brave_data':0x060011d4,'brave_sweep':0x060011f9}
 if kind in getters:a.add(b'\x04'+op(0x6f,getters[kind])) ;num14(a,'expect_id');a.jump(0x40,'end')
 if kind in {'world_data','brave_data','daily_data','summon_data','fertilizer_data','tower_data'}:save14(a,'service_turn',b'\x16')
 if kind=='god_fight':
  inc14(a,'god_count')
  save14(a,'god_ready',b'\x16')
  advance18(a,10)
  wait30(a,'god',15)
 if kind=='god_rank':save14(a,'god_rank_done',b'\x17')
 if kind=='summon_daily':
  # A real non-empty result is the only committed draw; a timeout never adds a count.
  a.add(b'\x04'+op(0x6f,0x06001075));a.jump(0x3a,'end');inc14(a,'summon_count');save14(a,'summon_uncertain102',b'\x16')
 set14(a,'pending','empty');note14(a,'ready');a.mark('end');return a.finish()
def summon_day18(a):
 get14(a,'day');a.add(op(0x28,0x0a000290));a.jump(0x3a,'summon_no_day');get14(a,'day');get14(a,'summon_day');a.add(op(0x28,0x0a000085));a.jump(0x3a,'summon_no_day');save14(a,'summon_count',b'\x16');save14(a,'summon_attempt',b'\x16');save14(a,'god_count',b'\x16');save14(a,'god_ad_attempt',b'\x16');save14(a,'god_rank_done',b'\x16');a.add(s14('summon_day'));get14(a,'day');a.add(op(0x28,0x06004ec1));a.add(pref_path30(s14('summon_day')));get14(a,'day');a.add(op(0x28,0x0a00020a)+op(0x28,PREF_SAVE30));save14(a,'summon_uncertain102',b'\x16');a.mark('summon_no_day')
def adventure18(a):
 a.add(now14());num14(a,'adventure_at');a.jump(0x3f,'adv_done')
 summon_day18(a)
 for n in range(24):num14(a,'adventure_phase');a.add(i16(n));a.jump(0x3b,'adv'+str(n))
 advance18(a,0);a.jump(0x38,'adv_done')
 for typ in range(1,5):
  q=(typ-1)*2;action=q+1;nextq=q+2
  a.mark('adv'+str(q));a.add(now14());num14(a,'trial_due47_'+str(typ));a.jump(0x3f,'daily_skip'+str(typ));manual_busy18(a,['DungeonDetailWindow'],'adv_done');save14(a,'trial_type',i16(typ));request18(a,'daily_data',msg16(0x06002e39,(0x06002e38,i16(typ))),action,i16(typ))
  a.mark('adv'+str(action));manual_busy18(a,['DungeonDetailWindow'],'adv_done');data=D18+op(0x7b,0x4003aee);a.add(data);a.jump(0x39,'daily_next'+str(typ));a.add(data+op(0x6f,0x06002e3f)+i16(typ));a.jump(0x40,'daily_next'+str(typ));trial_guard67(a,typ,data,nextq);trial_recover89(a,typ,data,q);a.add(data+op(0x6f,0x06002e47));a.jump(0x39,'daily_ad'+str(typ));trial_before67(a,typ,data);request18(a,'daily_sweep',msg16(0x06002e62,(0x06002e61,i16(typ))),q,i16(typ))
  a.mark('daily_ad'+str(typ));a.add(data+op(0x6f,0x06002e4b));a.jump(0x39,'daily_next'+str(typ));a.add(op(0x28,0x0a0004bb)+op(0x6f,0x060051a1));a.jump(0x39,'daily_next'+str(typ));ad=data+op(0x6f,0x06002e57);a.add(ad);a.jump(0x39,'daily_next'+str(typ));trial_before67(a,typ,data);request18(a,'advert',msg16(0x06000957,(0x06000956,ad)),q,ad)
  a.mark('daily_next'+str(typ));trial_deadline81(a,typ,data);a.mark('daily_skip'+str(typ));advance18(a,nextq);a.jump(0x38,'adv_done')
 a.mark('adv8');manual_busy18(a,['WorldBossWindow','WorldBossVictoryWindow'],'adv_done');save14(a,'world_ready',b'\x16');request18(a,'world_data',send14(0x0600111d),9)
 a.mark('adv9');skip30(a,'world',(10,'adventure_phase'),done='adv_done');manual_busy18(a,['WorldBossWindow','WorldBossVictoryWindow'],'adv_done');fresh17(a,'world_ready',15,'world_done');a.add(B18+op(0x6f,0x06005cc7));a.jump(0x39,'world_done');a.add(B18+op(0x6f,0x06005cc5)+b'\x16\x6a');a.jump(0x44,'world_first');a.add(B18+op(0x6f,0x06005cc5)+b'\x16\x6a');a.jump(0x3b,'world_first');request18(a,'world_sweep',send14(0x06001173),8)
 a.mark('world_first');team=B18+op(0x6f,0x06005cd3);a.add(team);a.jump(0x39,'world_done');a.add(team+op(0x6f,LTEAM18[0]));a.jump(0x39,'world_done');a.add(inst16('BattleData')+op(0x7b,0x4003a09));a.jump(0x3a,'adv_done')
 request18(a,'world_fight',msg16(0x06001140,(0x0600113b,team),(0x0600113d,B18+op(0x7b,0x4003a1c)),(0x0600113f,B18+op(0x7b,0x4003a1d))),8)
 a.mark('world_done');world_exhaust30(a);release30(a,'world');advance18(a,10);a.jump(0x38,'adv_done')
 a.mark('adv10');manual_busy18(a,['XWarBattleWindow','EmbattleWindow','JJCEmbattleWindow'],'adv_done');save14(a,'god_ready',b'\x16');request18(a,'god_data',send14(0x060033a6),11)
 a.mark('adv11');skip30(a,'god',(12,'adventure_phase'),done='adv_done');god_audit28(a);manual_busy18(a,['XWarBattleWindow','EmbattleWindow','JJCEmbattleWindow'],'adv_done');fresh17(a,'god_ready',180,'god_stale30')
 num14(a,'god_rank_done');a.jump(0x3a,'god_rank_finished')
 for f in [0x4004043,0x4004044]:
  a.add(X18+op(0x7b,f));a.jump(0x39,'rank_next'+hex(f));request18(a,'god_rank',send14(0x0600341d),10);a.mark('rank_next'+hex(f))
 a.mark('god_rank_finished');a.add(i16(40066)+op(0x28,0x06004e35)+b'\x16\x6a');a.jump(0x43,'god_free_ticket');a.add(X18+op(0x7b,0x4004024)+b'\x17');a.jump(0x40,'god_done');a.add(X18+op(0x7b,0x4004026));a.jump(0x39,'god_done');a.add(inst16('BattleData')+op(0x7b,0x4003a09));a.jump(0x3a,'adv_done');form=X18+op(0x7b,0x4004033);a.add(form);a.jump(0x39,'god_done');heroes=form+op(0x6f,0x0600130e);a.add(heroes);a.jump(0x39,'god_done');a.add(heroes+op(0x6f,LTEAM18[0]));a.jump(0x39,'god_done')
 save14(a,'god_before30',X18+op(0x7b,0x400402f));request18(a,'god_fight',msg16(0x06003403,(0x060033fe,heroes),(0x06003400,form+op(0x6f,0x06001310)),(0x06003402,form+op(0x6f,0x06001312))),11)
 a.mark('god_free_ticket');bonus_guard30(a);access19(a)
 a.mark('god_stale30');advance18(a,10);release30(a,'god');a.jump(0x38,'adv_done');a.mark('god_done');god_exhaust30(a);advance18(a,12);a.jump(0x38,'adv_done')
 a.mark('adv12');a.add(now14());num14(a,'brave_due47');a.jump(0x3c,'brave_poll48');advance18(a,14);a.jump(0x38,'adv_done');a.mark('brave_poll48');manual_busy18(a,['FubenWindow','FubenDetailWindow','FubenSweepWindow'],'adv_done');num14(a,'brave_id');a.jump(0x3a,'brave_id_ready');save14(a,'brave_id',b'\x17');a.mark('brave_id_ready');cfg=read17('brave_id')+op(0x8c,0x01000183)+op(0x28,0x2b0004d4);a.add(cfg);a.jump(0x39,'brave_done');a.add(cfg+op(0x7b,0x04000400)+op(0x28,0x0a0000bb)+op(0x7b,0x4003d32));a.jump(0x41,'brave_done');save14(a,'brave_ready',b'\x16');request18(a,'brave_data',msg16(0x060011bd,(0x060011bc,read17('brave_id'))),13,read17('brave_id'))
 a.mark('adv13');manual_busy18(a,['FubenWindow','FubenDetailWindow','FubenSweepWindow'],'adv_done');fresh17(a,'brave_ready',15,'brave_done');a.add(FB18+op(0x7b,0x4003bcf));num14(a,'brave_id');a.jump(0x40,'brave_done');save14(a,'brave_best',b'\x16');it=loop16(a,FB18+op(0x7b,0x4003bd0),LDIFF18,'brave_diffs','brave_select');a.add(it);a.jump(0x39,'brave_next');a.add(it+op(0x6f,0x060011c4)+b'\x17');a.jump(0x40,'brave_next');a.add(it+op(0x6f,0x060011c8)+b'\x17');a.jump(0x40,'brave_next');ach=it+op(0x6f,0x060011c0);a.add(ach);a.jump(0x39,'brave_next');a.add(ach+op(0x6f,LACH18[0])+b'\x19');a.jump(0x3f,'brave_next');a.add(FC18+it+op(0x6f,0x06005026));a.jump(0x39,'brave_next');difficulty=it+op(0x6f,0x060011be);a.add(difficulty);num14(a,'brave_best');a.jump(0x43,'brave_next');save14(a,'brave_best',difficulty);a.mark('brave_next');next16(a,'brave_diffs');a.mark('brave_select');num14(a,'brave_best');a.jump(0x39,'brave_done');a.add(FB18+op(0x7b,0x4003bd1));a.jump(0x39,'brave_done');a.add(FB18+op(0x7b,0x4003bd1)+op(0x28,0x06004e35)+b'\x16\x6a');a.jump(0x43,'brave_done');request18(a,'brave_sweep',msg16(0x060011f3,(0x060011f0,read17('brave_id')),(0x060011f2,read17('brave_best'))),12,read17('brave_id'))
 a.mark('brave_done');num14(a,'brave_id');a.add(b'\x17');a.jump(0x40,'brave_reset');save14(a,'brave_id',b'\x18');advance18(a,12);a.jump(0x38,'adv_done');a.mark('brave_reset');save14(a,'brave_due47',now14()+i16(3600)+b'\x58');save14(a,'brave_id',b'\x17');advance18(a,14);a.jump(0x38,'adv_done')
 a.mark('adv14');manual_busy18(a,['SummonWindow','SummonResultWindow','SummonTenWindow'],'adv_done');num14(a,'summon_count');a.add(b'\x18');a.jump(0x3c,'summon_done');num14(a,'summon_attempt');a.add(b'\x18');a.jump(0x3c,'summon_done');save14(a,'summon_ready',b'\x16');request18(a,'summon_data',send14(0x06001059),15)
 a.mark('adv15');skip30(a,'summon',(16,'adventure_phase'),done='adv_done');manual_busy18(a,['SummonWindow','SummonResultWindow','SummonTenWindow'],'adv_done');fresh17(a,'summon_ready',15,'summon_done');num14(a,'summon_count');a.add(b'\x18');a.jump(0x3c,'summon_done');a.add(U18+op(0x6f,0x060062ff));a.jump(0x39,'summon_send');a.add(U18+op(0x6f,0x060062ff)+b'\x17');a.jump(0x40,'summon_ticket');a.add(op(0x28,0x0a0004bb)+op(0x6f,0x060051a1));a.jump(0x3a,'summon_send');a.jump(0x38,'summon_done');a.mark('summon_ticket');a.add(i16(40011)+op(0x28,0x06004e35)+b'\x17\x6a');a.jump(0x3f,'summon_done');a.mark('summon_send');request18(a,'summon_daily',msg16(0x0600106e,(0x0600106d,b'\x16')),14)
 a.mark('summon_done');num14(a,'summon_count');a.add(b'\x18');a.jump(0x3f,'summon_wait30');complete30(a,'summon');a.jump(0x38,'summon_exit30');a.mark('summon_wait30');wait30(a,'summon');a.mark('summon_exit30');advance18(a,16);a.jump(0x38,'adv_done')
 a.mark('adv16');request18(a,'fertilizer_data',send14(0x060036ce),17)
 a.mark('adv17');skip30(a,'fertilizer_ads',(18,'adventure_phase'),done='adv_done');fresh17(a,'fertilizer_ready',15,'fert_ad_done');num14(a,'fertilizer_left');a.jump(0x39,'fert_ad_done');num14(a,'fertilizer_cd');a.jump(0x3a,'fert_ad_done');num14(a,'fertilizer_ad');a.jump(0x39,'fert_ad_done');a.add(op(0x28,0x0a0004bb)+op(0x6f,0x060051a1));a.jump(0x39,'fert_ad_done');request18(a,'advert',msg16(0x06000957,(0x06000956,read17('fertilizer_ad'))),16,read17('fertilizer_ad'));a.mark('fert_ad_done');fertilizer_end30(a);advance18(a,18);a.jump(0x38,'adv_done')
 a.mark('adv18');manual_busy18(a,['EndlessTowerChallengeWindow','EndlessTowerWindow'],'adv_done');request18(a,'tower_data',tower_query26(),19)
 a.mark('adv19');skip30(a,'tower',(20,'adventure_phase'),done='adv_done');fresh17(a,'tower_ready26',15,'adv_cycle_done');num14(a,'tower_left');a.jump(0x39,'adv_cycle_done');num14(a,'tower_ad');a.jump(0x39,'adv_cycle_done');a.add(op(0x28,0x0a0004bb)+op(0x6f,0x060051a1));a.jump(0x39,'adv_cycle_done');request18(a,'tower_ad_claim26',msg16(0x06000957,(0x06000956,read17('tower_ad'))),18,read17('tower_ad'))
 a.mark('adv_cycle_done');fresh17(a,'tower_ready26',180,'tower_wait30');num14(a,'tower_left');a.jump(0x3a,'tower_wait30');complete30(a,'tower');a.jump(0x38,'tower_end30');a.mark('tower_wait30');wait30(a,'tower',300);a.mark('tower_end30');advance18(a,20);a.jump(0x38,'adv_done');mine_ads26(a);a.mark('adv_done')
def services18(a):
 # A reply continuation can skip up to fourteen empty service slots in one
 # invocation. A send exits immediately; ordinary native timer remains intact.
 save14(a,'sweep67',b'\x16');a.mark('service_loop67');inc14(a,'sweep67')
 num14(a,'service_turn');a.add(i16(7));a.jump(0x3b,'service_ads68');num14(a,'service_turn');a.add(i16(6));a.jump(0x3b,'service_phantom31');num14(a,'service_turn');a.add(i16(5));a.jump(0x3b,'service_guild27');num14(a,'service_turn');a.jump(0x39,'service_adventure');num14(a,'service_turn');a.add(b'\x17');a.jump(0x3b,'service_manor');num14(a,'service_turn');a.add(b'\x18');a.jump(0x3b,'service_19');num14(a,'service_turn');a.add(b'\x19');a.jump(0x3b,'service_dispatch23');save14(a,'service_turn',b'\x16');a.jump(0x38,'services_other')
 a.mark('service_adventure');save14(a,'service_turn',b'\x17');adventure18(a);a.jump(0x38,'services_other')
 a.mark('service_manor');save14(a,'service_turn',b'\x18');worker17(a);a.jump(0x38,'services_other')
 a.mark('service_19');save14(a,'service_turn',b'\x19');worker19(a)
 a.jump(0x38,'services_other');a.mark('service_dispatch23');save14(a,'service_turn',i16(5));a.add(dispatch_lane32(True))
 a.jump(0x38,'services_other');a.mark('service_guild27');save14(a,'service_turn',i16(6));guild27(a);a.jump(0x38,'services_other');a.mark('service_phantom31');save14(a,'service_turn',i16(7));phantom31(a);a.jump(0x38,'services_other');a.mark('service_ads68');save14(a,'service_turn',b'\x16');ad_resource68(a);a.mark('services_other');serial_quiet47(a);service_tail30(a);extras67(a);a.mark('services_done')
 num14(a,'fast_only');a.jump(0x39,'services_end67')
 for pending67 in ['pending','dispatch32_pending','park27_pending']:
  get14(a,pending67);a.add(op(0x28,0x0a000290));a.jump(0x39,'services_end67')
 num14(a,'sweep67');a.add(i16(14));a.jump(0x3f,'service_loop67');a.mark('services_end67')
