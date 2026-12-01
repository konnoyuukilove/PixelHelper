# v19: background worker and explicit ownership for overlapping protocols.
ACK19={38402:'farm19_data',38458:'farm_ad',38478:'farm_gifts',38480:'farm_gift',32102:'forge_data',32104:'forge',37302:'mine_self',37304:'mine_friends',37306:'mine_detail',37308:'mine_snatch',36902:'access_data',36904:'access_claim'}
# 38402 remains shared with v17 farm_data; dispatch its second owner explicitly.
ACK19_RVAS={handler14(str(k)) for k in ACK19}
SM19=inst16('SmithyData');SC19=inst16('SmithyController');MC19=inst16('MineCaveData');RC19=inst16('ResNotEnoughData')
LBUILD19=fl16(0x4003b71);LPAGE19=gl16(0x060037ab);LGP19=gl16(0x060037a6);LFR19=gl16(0x0600612e)
ACCESS19=RC19+b'\x18'+op(0x6f,0x060062e3)
def owned19(rv,kind):
 a=IL()
 special={handler14('38102'):'god_data',handler14('38402'):'farm19_data',**ADS26_ALTS}
 if rv in special:
  alt=special[rv];eq14(a,'pending',alt,'alt');a.add(owns_reply18(kind));a.jump(0x38,'done');a.mark('alt');a.add(owns_reply18(alt));a.mark('done')
 else:a.add(owns_reply18(kind))
 return a.finish()
def simple_ack19(kind,check=None):
 a=IL();exists(a,262144);a.jump(0x39,'done');eq14(a,'pending',kind,'match');a.jump(0x38,'done');a.mark('match')
 if kind=='mine_self':
  owner=b'\x04'+op(0x6f,0x06002f65);a.add(owner);a.jump(0x39,'done');a.add(owner+op(0x6f,0x06002f8d)+op(0x28,0x0a0003f1)+op(0x7b,0x4003f46));a.jump(0x40,'done')
 if check:a.add(check[0]+check[1]);a.jump(0x40,'done')
 if kind in {'god_data','access_data','access_claim'}:save14(a,'service_turn',b'\x16')
 if kind in {'mine_self','mine_friends','mine_detail','farm19_data','forge_data','farm_gifts'}:save14(a,'service_turn',b'\x18')
 if kind=='mine_snatch':set14(a,'rpc_state42','rpc_result42');save14(a,'extra_phase',i16(6));save14(a,'mine_due27',b'\x16');save14(a,'mine_retry_at',now14()+i16(1)+b'\x58');save14(a,'service_turn',b'\x18')
 if kind=='forge':save14(a,'extra_phase',i16(4));save14(a,'service_turn',i16(2));save14(a,'forge_ready',b'\x16');a.add(SM19+b'\x16'+op(0x7d,0x4003fbb))
 if kind=='access_claim':
  info=b'\x04'+op(0x6f,0x06002e13);a.add(info);a.jump(0x39,'done');a.add(info+op(0x6f,0x06002df0)+b'\x18');a.jump(0x40,'done');a.add(info+op(0x6f,0x06002df2));num14(a,'access_buy30');a.jump(0x43,'credit_not_advanced30');save14(a,'god_bonus30',now14());save14(a,'god_bonus_before30',X18+op(0x7b,0x400402f));save14(a,'god_bonus_reset30',read17('reset30'));save14(a,'god_ad_attempt',b'\x17');a.jump(0x38,'credit_checked30');a.mark('credit_not_advanced30');save14(a,'god_bonus30',b'\x16');wait30(a,'god',60);a.mark('credit_checked30');save14(a,'access_ready',b'\x16');advance18(a,10)
 set14(a,'pending','empty');save14(a,'recover',b'\x16');note14(a,'ready');a.mark('done');return a.finish()
def ack19(rv,kind):
 if rv==handler14('38102'):
  a=IL();eq14(a,'pending','god_data','god');a.add(ack16('common_list'));a.jump(0x38,'done');a.mark('god');a.add(simple_ack19('god_data'));a.mark('done');return a.finish()
 if rv==handler14('38402'):
  a=IL();eq14(a,'pending','farm19_data','farm');a.add(ack17('farm_data'));a.jump(0x38,'done');a.mark('farm');a.add(simple_ack19('farm19_data'));a.mark('done');return a.finish()
 if rv not in ACK19_RVAS:return b''
 kind=ACK19[next(k for k in ACK19 if handler14(str(k))==rv)]
 checks={
 'farm_ad':(b'\x04'+op(0x6f,0x0600371d),read17('farm_ad_id')),
 'farm_gift':(b'\x04'+op(0x6f,0x060037b3),read17('farm_gift_id')),
 'mine_detail':(b'\x04'+op(0x6f,0x06002fbb),read64_19('mine_target')),
 'mine_snatch':(b'\x04'+op(0x6f,0x06002fd9),read64_19('mine_target'))}
 if kind=='access_data':
  a=IL();route_match29(a,i16(40066),'done','way_ok29');a.mark('way_ok29');a.add(simple_ack19(kind));a.mark('done');return a.finish()
 return simple_ack19(kind,checks.get(kind))
def read64_19(key):return s14(key)+op(0x28,0x06004ec0)+op(0x28,0x0a00017f)+b'\x6a' # replaced below with Int64.Parse
# IDs are Int64: retain full width using the native Int64.Parse(string) member.
PARSE64_19=next(0x0a000001+j for j,m in enumerate(p.net.mdtables.MemberRef.rows) if str(m.Name)=='Parse' and m.Class.table.name=='TypeRef' and str(m.Class.row.TypeName)=='Int64' and m.Signature.value==bytes.fromhex('00010a0e'))
def read64_19(key):return s14(key)+op(0x28,0x06004ec0)+op(0x28,PARSE64_19)
def save64_19(a,key,value):
 token=0x01000001+next(j for j,t in enumerate(p.net.mdtables.TypeRef.rows) if str(t.TypeName)=='Int64');a.add(s14(key)+value+op(0x8c,token)+op(0x6f,0x0a0000ec)+op(0x28,0x06004ec1))
def observe19(rv):
 a=IL();num14(a,'reply_candidate');a.jump(0x39,'done')
 opcode=next((k for k in ACK19 if handler14(str(k))==rv),0)
 if opcode==37302:
  owner=b'\x04'+op(0x6f,0x06002f65);a.add(owner);a.jump(0x39,'done');a.add(owner+op(0x6f,0x06002f8d)+op(0x28,0x0a0003f1)+op(0x7b,0x4003f46));a.jump(0x40,'done')
 if opcode in [38402,32102,37302,37304,37306,36902]:
  key={38402:'farm19_ready',32102:'forge_ready',37302:'mine_ready',37304:'mine_ready',37306:'mine_detail_ready',36902:'access_ready'}[opcode];save14(a,key,now14())
 if opcode in [37302,37308]:
  count_mines28(a,opcode)
 if opcode==37306:
  a.add(b'\x04'+op(0x6f,0x06002fc5));a.jump(0x3a,'done');save14(a,'mine_detail_ready',b'\x16')
 if opcode==38478:
  save14(a,'farm_gift_id',b'\x16');save14(a,'farm_gift_ready',now14());pages=b'\x04'+op(0x6f,0x060037ab)
  page=loop16(a,pages,LPAGE19,'pages','done');a.add(page);a.jump(0x39,'page_next');g=loop16(a,page+op(0x6f,0x060037a6),LGP19,'gifts','page_next',1)
  a.add(g);a.jump(0x39,'gift_next');a.add(g+op(0x6f,0x0600377b));a.jump(0x39,'gift_next');a.add(g+op(0x6f,0x06003781)+op(0x28,0x0a000290));a.jump(0x39,'gift_next')
  cost=g+op(0x6f,0x06003785);a.add(cost);a.jump(0x39,'gift_free');a.add(cost+op(0x6f,gl16(0x06003785)[0]));a.jump(0x3a,'gift_next');a.mark('gift_free');save14(a,'farm_gift_id',g+op(0x6f,0x06003779));a.jump(0x38,'done');a.mark('gift_next');next16(a,'gifts',1);a.mark('page_next');next16(a,'pages')
 a.mark('done');return a.finish()
def stage19(a,n):save14(a,'extra_phase',i16(n))
def req19(a,kind,action,n):
 if kind.startswith('mine_'):
  # Advance only inside the guarded send. A rate-limited/blocked own query
  # must stay at phase6, rather than consume phase7 with no fresh snapshot.
  send=IL();stage19(send,n);req16(a,kind,send.finish()+action,0)
 else:stage19(a,n);req16(a,kind,action,0)
def access19(a):
 a.add(op(0x28,0x0a0004bb)+op(0x6f,0x060051a1));a.jump(0x39,'god_done')
 num14(a,'access_ready');a.jump(0x39,'access_query');a.add(now14());num14(a,'access_ready');a.add(b'\x59'+i16(15));a.jump(0x3c,'access_query')
 a.add(ACCESS19);a.jump(0x39,'god_done');a.add(ACCESS19+op(0x6f,0x06002df8));a.jump(0x3a,'god_done');a.add(ACCESS19+op(0x6f,0x06002df2)+ACCESS19+op(0x6f,0x06002df4));a.jump(0x41,'god_done');save14(a,'access_buy30',ACCESS19+op(0x6f,0x06002df2));request18(a,'access_claim',msg16(0x06002e12,(0x06002e0f,i16(40066)),(0x06002e11,b'\x18')),10)
 a.mark('access_query');request18(a,'access_data',msg16(0x06002ded,(0x06002dec,i16(40066))),11)
def mine_key24():return s14('mine_backoff24')+s14('mine_target')+op(0x28,0x06004ec0)+op(0x28,0x0a0001cf)
def mine_audit24(rv):
 if rv!=handler14('37308'):return b''
 a=IL();eq14(a,'pending','mine_snatch','match');a.jump(0x38,'done');a.mark('match');cap_log23(a)
 a.add(s14('log_req'));get14(a,'log_req');a.add(now14()+op(0x8c,0x0100014a)+op(0x6f,0x0a0000ec)+s14('mine_reply24')+op(0x28,0x0a0001cf));get14(a,'mine_target');a.add(op(0x28,0x0a0001cf)+s14('mine_reply_id24')+op(0x28,0x0a0001cf)+b'\x04'+op(0x6f,0x06002fd9)+op(0x8c,0x01000001+next(j for j,t in enumerate(p.net.mdtables.TypeRef.rows) if str(t.TypeName)=='Int64'))+op(0x6f,0x0a0000ec)+op(0x28,0x0a0001cf)+s14('mine_reply_result24')+op(0x28,0x0a0001cf)+b'\x04'+op(0x6f,0x06002fdb)+op(0x8c,0x01000183)+op(0x6f,0x0a0000ec)+op(0x28,0x0a0001cf)+s14('newline')+op(0x28,0x0a0001cf)+op(0x28,0x0a0001cf)+op(0x28,0x06004ec1));a.mark('done');return a.finish()
def mine_late24(rv):
 if rv!=handler14('37308'):return b''
 a=IL();exists(a,262144);a.jump(0x39,'done');num14(a,'mine_sent_at');a.jump(0x39,'done');a.add(now14());num14(a,'mine_sent_at');a.add(b'\x59'+i16(300));a.jump(0x3c,'done');a.add(b'\x04'+op(0x6f,0x06002fd9)+read64_19('mine_sent_target'));a.jump(0x40,'done');save14(a,'reply_bg',b'\x17');a.mark('done');return a.finish()
def mine_timeout24(a):
 eq14(a,'pending','mine_snatch','mine_timeout24');a.jump(0x38,'mine_timeout24_done');a.mark('mine_timeout24');save14(a,'mine_due27',b'\x16');save14(a,'mine_retry_at',now14()+i16(30)+b'\x58');save14(a,'extra_phase',i16(6));save14(a,'mine_ready',b'\x16');save14(a,'mine_detail_ready',b'\x16');main_log21(a,'mine_timeout24');a.mark('mine_timeout24_done')
def worker19(a):
 eq14(a,'park27_pending','mine_snatch','extra_done')
 for n in range(11):num14(a,'extra_phase');a.add(i16(n));a.jump(0x3b,'extra'+str(n))
 stage19(a,0);a.jump(0x38,'extra_done')
 a.mark('extra0');elapsed14(a,'farm19_ready',300,'building_cached30');manual_busy18(a,['FarmWindow','FarmLevelUpWindow'],'extra_done');req19(a,'farm19_data',send14(0x06003502),1)
 a.mark('building_cached30');stage19(a,1);a.jump(0x38,'extra_done');a.mark('extra1');manual_busy18(a,['FarmWindow','FarmLevelUpWindow'],'extra_done');fresh17(a,'farm19_ready',15,'building_done');a.add(op(0x28,0x0a0004bb)+op(0x6f,0x060051a1));a.jump(0x39,'building_done');a.add(F17+op(0x7b,0x4003b6c));a.jump(0x39,'building_done');a.add(F17+op(0x7b,0x4003b6e)+b'\x16'+op(0x28,0x06004f0b));a.jump(0x42,'building_done')
 building=loop16(a,F17+op(0x7b,0x4003b71),LBUILD19,'buildings','building_done');a.add(building);a.jump(0x39,'building_next');a.add(building+op(0x6f,0x06003514)+b'\x16\x6a');a.jump(0x43,'building_next');save14(a,'farm_ad_id',building+op(0x6f,0x0600350e));req19(a,'farm_ad',msg16(0x0600371c,(0x0600371b,read17('farm_ad_id'))),0);a.mark('building_next');next16(a,'buildings')
 a.mark('building_done');stage19(a,2);a.jump(0x38,'extra_done')
 a.mark('extra2');skip30(a,'farm_gifts',(4,'extra_phase'));manual_busy18(a,['FarmPackWindow'],'extra_done');req19(a,'farm_gifts',send14(0x06003778),3)
 a.mark('extra3');skip30(a,'farm_gifts',(4,'extra_phase'));manual_busy18(a,['FarmPackWindow'],'extra_done');fresh17(a,'farm_gift_ready',15,'gifts_done');num14(a,'farm_gift_id');a.jump(0x39,'gifts_done');req19(a,'farm_gift',msg16(0x060037b2,(0x060037b1,read17('farm_gift_id'))),2);a.mark('gifts_done');num14(a,'farm_gift_id');a.jump(0x3a,'gift_wait30');complete30(a,'farm_gifts');a.mark('gift_wait30');stage19(a,4);a.jump(0x38,'extra_done')
 a.mark('extra4');elapsed14(a,'forge_ready',300,'forge_cached30');manual_busy18(a,['SmithyWindow'],'extra_done');req19(a,'forge_data',send14(0x06000c00),5)
 a.mark('extra5');manual_busy18(a,['SmithyWindow'],'extra_done');fresh17(a,'forge_ready',15,'forge_done');a.add(SM19+op(0x7b,0x4003fb7));a.jump(0x39,'forge_done')
 # Current native forge selection; a pristine account defaults to the first unlocked type.
 a.add(SM19+op(0x7b,0x4003fba));a.jump(0x3a,'forge_type');a.add(SM19+b'\x17'+op(0x7d,0x4003fba));a.mark('forge_type');a.add(SM19+SM19+op(0x7b,0x4003fba)+op(0x6f,0x060062f4));a.jump(0x39,'forge_done')
 # Explicitly verify all native material costs; never use a red-dot shortcut as affordability.
 cfg=op(0x72,tok_at(0x4ecc4,0xc))+SM19+op(0x7b,0x4003fba)+op(0x8c,0x01000183)+op(0x6f,0x0a0000ec)+b'\x17'+op(0x28,0x2b000202)
 a.add(cfg);a.jump(0x39,'forge_done');a.add(b'\x18\x0b');a.mark('forge_retry');a.add(b'\x16\x0a');a.mark('forge_material');a.add(b'\x06'+cfg+op(0x7b,0x04000129)+b'\x8e\x69');a.jump(0x3c,'forge_send');a.add(cfg+op(0x7b,0x04000129)+b'\x06\x95'+op(0x28,0x06004e35));a.add(cfg+op(0x7b,0x0400012a)+b'\x06\x95\x6a');a.add(b'\x07\x18');a.jump(0x40,'forge_cost');a.add(b'\x1f\x0a\x6a\x5a');a.mark('forge_cost');a.jump(0x44,'forge_not_afford');a.add(b'\x06\x17\x58\x0a');a.jump(0x38,'forge_material');a.mark('forge_not_afford');a.add(b'\x07\x17');a.jump(0x3b,'forge_done');a.add(b'\x17\x0b');a.jump(0x38,'forge_retry')
 a.mark('forge_send');req19(a,'forge',msg16(0x06000c12,(0x06000c0f,SM19+op(0x7b,0x4003fba)),(0x06000c11,b'\x07')),6)
 a.mark('forge_cached30');a.mark('forge_done');stage19(a,6);a.jump(0x38,'extra_done')
 a.mark('extra6');a.add(now14());num14(a,'mine_due27');a.jump(0x3f,'mine_cached40');a.add(now14());num14(a,'mine_retry_at');a.jump(0x3f,'extra_done');mine_manual28(a,'extra_done');req19(a,'mine_self',msg16(0x06002f52,(0x06002f4f,op(0x28,0x0a0003f1)+op(0x7b,0x4003f46)),(0x06002f51,b'\x17')),7)
 a.mark('extra7');collect_mine27(a);num14(a,'mine_slots');a.add(b'\x19');a.jump(0x3c,'mine_done');mine_pass_start84(a);save14(a,'mine_offset',b'\x16');req19(a,'mine_friends',send14(0x06002f8c),8)
 a.mark('extra8');a.mark('mine_scan29');num14(a,'mine_slots');a.add(b'\x19');a.jump(0x3c,'mine_done');mine_manual28(a,'extra_done');fresh17(a,'mine_ready',120,'mine_done');base=MC19+op(0x6f,0x0600612e);a.add(base);a.jump(0x39,'mine_done');a.add(base+op(0x6f,LFR19[0]));num14(a,'mine_offset');a.jump(0x43,'mine_done')
 it=base+base+op(0x6f,LFR19[0])+b'\x17\x59'+read17('mine_offset')+b'\x59'+op(0x6f,LFR19[1]);inc14(a,'mine_offset');# index uses offset-1 after increment
 it=base+base+op(0x6f,LFR19[0])+read17('mine_offset')+b'\x59'+op(0x6f,LFR19[1]);a.add(it);a.jump(0x39,'mine_scan29');mine_row_audit36(a,it);a.add(it+op(0x6f,0x06002fa8));a.jump(0x39,'mine_scan29');a.add(it+op(0x6f,0x06002fac));a.jump(0x3a,'mine_scan29');a.add(it+op(0x6f,0x06002fae));a.jump(0x3a,'mine_scan29');a.add(it+op(0x6f,0x06002fa6));a.jump(0x39,'mine_scan29');a.add(it+op(0x6f,0x06002fa6)+op(0x6f,0x06002f99));a.jump(0x3a,'mine_scan29');save64_19(a,'mine_target',it+op(0x6f,0x06002fa6)+op(0x6f,0x06002f8d));a.add(read64_19('mine_target')+op(0x28,0x0a0003f1)+op(0x7b,0x4003f46));a.jump(0x3b,'mine_scan29');mine_pass_candidate84(a);a.add(mine_key24()+op(0x28,0x06004ec0)+b'\x25'+op(0x28,0x0a000290));a.jump(0x3a,'mine_not_cooled24');a.add(op(0x28,0x0a00017f)+now14());a.jump(0x3d,'mine_scan29');a.jump(0x38,'mine_allowed24');a.mark('mine_not_cooled24');a.add(b'\x26');a.mark('mine_allowed24');save14(a,'mine_detail_ready',b'\x16');save14(a,'mine_hold34',now14()+i16(45)+b'\x58');stage19(a,9);save14(a,'service_turn',i16(2));a.jump(0x38,'end')
 a.mark('extra9');mine_manual28(a,'extra_done');num14(a,'mine_hold34');a.jump(0x39,'mine_hold_start34');a.add(now14());num14(a,'mine_hold34');a.jump(0x41,'mine_next');a.jump(0x38,'mine_hold_ready34');a.mark('mine_hold_start34');save14(a,'mine_hold34',now14()+i16(45)+b'\x58');a.mark('mine_hold_ready34');details28(a,'why_mine28',s14('mine_wait34'));combat_guard27(a,'extra_done');num14(a,'mine_detail_ready');a.jump(0x39,'mine_detail_query34');fresh17(a,'mine_detail_ready',15,'mine_detail_query34');a.jump(0x38,'mine_detail_have34');a.mark('mine_detail_query34');req19(a,'mine_detail',msg16(0x06002fba,(0x06002fb9,read64_19('mine_target'))),9);a.mark('mine_detail_have34');a.add(MC19+op(0x6f,0x06006100));a.jump(0x3a,'mine_occupied36');a.add(i16(1039)+op(0x28,0x06004e35)+MC19+op(0x6f,0x06006112)+b'\x6a');a.jump(0x44,'mine_energy36');a.add(op(0x28,0x0a0004bf)+op(0x7b,0x4003a09));a.jump(0x3a,'extra_done');combat_guard27(a,'extra_done');
 save14(a,'mine_hold34',b'\x16');req19(a,'mine_snatch',msg16(0x06002fd8,(0x06002fcf,read64_19('mine_target')),(0x06002fd1,mine_team38()),(0x06002fd3,b'\x16\x6a'),(0x06002fd7,op(0x28,0x0a000659)+op(0x6f,0x06005e68))),10)
 a.mark('extra10');stage19(a,8);a.jump(0x38,'extra_done');a.mark('mine_occupied36');details28(a,'why_mine28',s14('mine_occupied36'),True);a.jump(0x38,'mine_next');a.mark('mine_energy36');details28(a,'why_mine28',s14('mine_energy36'),True);a.jump(0x38,'mine_pause36');a.mark('mine_team36');details28(a,'why_mine28',s14('mine_team36'),True);a.mark('mine_pause36');save14(a,'mine_scan_until36',b'\x16');mine_deadline30(a);stage19(a,0);a.jump(0x38,'extra_done');a.mark('mine_next');save14(a,'mine_hold34',b'\x16');stage19(a,8);a.jump(0x38,'extra_done');a.mark('mine_cached40');details28(a,'why_mine28',join28(s14('mine_wait40'),str28(read17('mine_due27'),'Int32'),s14('diag28_sep'),str28(read17('mine_retry_at'),'Int32')));stage19(a,0);a.jump(0x38,'extra_done');a.mark('mine_done');mine_pass_finish84(a);details28(a,'why_mine28',s14('mine_skip36'),True);save14(a,'mine_scan_until36',b'\x16');mine_deadline30(a);stage19(a,0);a.mark('extra_done')
def red19():return b''
methods.append((0x7f6e4,0,code(0x7f6e4),0))

def recover_main19():
 # Only a replay which the native data already declares finished is recoverable.
 # Never clear in-battle flags or manufacture a battle result.
 a=IL();data=op(0x28,0x0a0000bb);a.add(data+op(0x7b,0x4003d4b));a.jump(0x39,'done');a.add(data+op(0x6f,0x0600609c));a.jump(0x39,'done');a.add(data+op(0x6f,0x0600609e));a.jump(0x39,'done');a.add(data+op(0x6f,0x060060b2));a.jump(0x39,'done')
 fs=p.net.mdtables.Field.rows[0x3d4e-1].Signature.value[-1];tn={8:'Int32',9:'UInt32',10:'Int64',11:'UInt64'}[fs];bt=0x01000001+next(j for j,t in enumerate(p.net.mdtables.TypeRef.rows) if str(t.TypeName)==tn)
 ident=data+op(0x7b,0x4003d4e)+op(0x8c,bt)+op(0x6f,0x0a0000ec)
 a.add(ident);get14(a,'main_recovered');a.add(op(0x28,0x0a000085));a.jump(0x3a,'done');a.add(ident);get14(a,'main_request');a.add(op(0x28,0x0a000085));a.jump(0x3a,'wait')
 a.add(s14('main_request')+ident+op(0x28,0x06004ec1));save14(a,'main_request_at',now14());a.jump(0x38,'done');a.mark('wait');elapsed14(a,'main_request_at',15,'done');a.add(s14('main_recovered')+ident+op(0x28,0x06004ec1));main_log21(a,'main_recover21');a.add(data+op(0x6f,0x060060b3));a.jump(0x39,'lose');a.add(b'\x02'+op(0x28,0x060064e7));a.jump(0x38,'done');a.mark('lose');a.add(b'\x02'+op(0x28,0x060064e8));a.mark('done');return a.finish()
