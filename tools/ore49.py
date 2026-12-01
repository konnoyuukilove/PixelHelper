# Stop every automatic mutation when the current bounded snapshot contains a
# gold egg. Manual game input remains available; no persistent halt latch.
def ore_gold75(a,grid,q):
 snap=read17('ore_snap49');a.add(snap+i16(6)+b'\x59'+i16(6)+b'\x5a\x0a')
 a.add(b'\x06\x16');a.jump(0x3c,q+'_gold_start75');a.add(b'\x16\x0a');a.mark(q+'_gold_start75')
 a.mark(q+'_gold_loop75');a.add(b'\x06'+grid+op(0x6f,ORE48_LIST[0]));a.jump(0x3c,q+'_gold_done75')
 a.add(b'\x06'+snap+i16(12)+b'\x58'+i16(6)+b'\x5a');a.jump(0x3c,q+'_gold_done75')
 it=grid+b'\x06'+op(0x6f,ORE48_LIST[1]);a.add(it);a.jump(0x39,q+'_gold_next75')
 a.add(it+op(0x6f,0x06002be3)+i16(9003));a.jump(0x40,q+'_gold_next75')
 ore_feedback62(a,'ore_gold75');a.jump(0x38,q+'_release')
 a.mark(q+'_gold_next75');a.add(b'\x06\x17\x58\x0a');a.jump(0x38,q+'_gold_loop75');a.mark(q+'_gold_done75')

# Runtime/Java planner mailbox. Native main thread owns every mutation.
def ore_text49(a,key,value):a.add(s14(key)+value+op(0x28,0x06004ec1))
def ore_file49(a,path,value):a.add(s14(path)+value+op(0x28,write_token))
def ore_observe62(a,top,grid,q):
 full_snapshot56(a,top,grid,q)
 ore_snapshot53(a,top,grid,q)
 get14(a,'ore_map49');get14(a,'ore_prev49');a.add(op(0x28,0x0a000085));a.jump(0x39,q+'_publish103');elapsed14(a,'ore_publish_at103',5,q+'_published');a.mark(q+'_publish103');save14(a,'ore_publish_at103',now14())
 inc14(a,'ore_seq49');ore_text49(a,'ore_nonce49',join28(str28(now14(),'Int32'),s14('ore_colon49'),str28(read17('ore_seq49'),'Int32')))
 ore_text49(a,'ore_prev49',s14('ore_map49')+op(0x28,0x06004ec0))
 ore_file49(a,'ore_snapshot_path49',join28(s14('ore_nonce49')+op(0x28,0x06004ec0),s14('newline'),s14('ore_map49')+op(0x28,0x06004ec0),s14('ore_end49')))
 a.mark(q+'_published')

def ore_plan49(a,top,grid,q):
 it=grid+b'\x06'+op(0x6f,ORE48_LIST[1])
 a.add(s14('ore_pause_path62')+op(0x28,0x0a0000e1));a.jump(0x39,q+'_not_paused62');ore_feedback62(a,'ore_paused62');a.jump(0x38,q+'_release');a.mark(q+'_not_paused62')
 num14(a,'ore_halt48');a.jump(0x39,q+'_not_halted62');ore_feedback62(a,'ore_timeout48');a.jump(0x38,q+'_release');a.mark(q+'_not_halted62');calibration50(a,top,q)
 a.add(s14('record_path53')+op(0x28,0x0a0000e1));a.jump(0x39,q+'_not_record62');ore_feedback62(a,'ore_record62');a.jump(0x38,q+'_release');a.mark(q+'_not_record62');ore_gold75(a,grid,q);ore_feedback62(a,'ore_ready62')
 a.add(s14('ore_plan_path49')+op(0x28,0x0a0000e1));a.jump(0x39,q+'_release')
 ore_text49(a,'ore_planraw49',s14('ore_plan_path49')+op(0x28,0x0a0000d9))
 lines=s14('ore_planraw49')+op(0x28,0x06004ec0)+i16(10)+b'\x17'+op(0x6f,0x0a000182)
 a.add(lines+b'\x8e\x69'+i16(4));a.jump(0x40,q+'_release')
 a.add(lines+b'\x16\x9a');get14(a,'ore_nonce49');a.add(op(0x28,0x0a000085));a.jump(0x39,q+'_release')
 for index,key in [(1,'ore_index48'),(2,'ore_grid48'),(3,'ore_tool49')]:save14(a,key,lines+i16(index)+b'\x9a'+op(0x28,0x0a00017f))
 num14(a,'ore_index48');a.add(b'\x0a\x06\x16');a.jump(0x3f,q+'_release');a.add(b'\x06'+grid+op(0x6f,ORE48_LIST[0]));a.jump(0x3c,q+'_release')
 a.add(it);a.jump(0x39,q+'_release');a.add(it+op(0x6f,0x06002bdd));num14(a,'ore_grid48');a.jump(0x40,q+'_release')
 for ranged56 in [1028,1029]:
  num14(a,'ore_tool49');a.add(i16(ranged56));a.jump(0x3b,q+'_reach56')
 a.add(it+op(0x6f,0x06002be5)+b'\x17');a.jump(0x40,q+'_release');a.mark(q+'_reach56')
 a.add(it+op(0x6f,0x06002bdf)+b'\x18');a.jump(0x42,q+'_release')
 num14(a,'ore_tool49');a.add(b'\x0b\x07');a.jump(0x3a,q+'_paidtool')
 a.add(it+op(0x6f,0x06002bdf));a.jump(0x3a,q+'_release');a.add(it+op(0x6f,0x06002be3));a.jump(0x39,q+'_release');a.jump(0x38,q+'_send49')
 a.mark(q+'_paidtool')
 a.add(b'\x07'+i16(1026));a.jump(0x40,q+'_range56');a.add(it+op(0x6f,0x06002bdf)+it+op(0x6f,0x06002be3)+b'\x60');a.jump(0x39,q+'_release');a.mark(q+'_range56')
 for tool in [1026,1028,1029]:a.add(b'\x07'+i16(tool));a.jump(0x3b,q+'_toolvalid49')
 a.jump(0x38,q+'_release');a.mark(q+'_toolvalid49');a.add(b'\x07'+op(0x28,0x06004e35)+b'\x16\x6a');a.jump(0x3e,q+'_release')
 a.mark(q+'_send49');ore_text49(a,'ore_action_nonce63',s14('ore_nonce49')+op(0x28,0x06004ec0));set14(a,'serial_family47','ore_pick48');save14(a,'serial_lane47',b'\x15');save14(a,'serial_started47',now14())
 save14(a,'ore_wait48',b'\x17');save14(a,'ore_ack48',b'\x16');save14(a,'ore_sent48',now14());ore_text49(a,'ore_prev49',s14('empty'))
 for tool62,label62 in [(1026,'ore_pick_sent62'),(1028,'ore_drill_sent62'),(1029,'ore_bomb_sent62'),(0,'ore_free_sent62')]:
  a.add(b'\x07'+i16(tool62));a.jump(0x40,q+'_feedback_'+str(tool62));ore_feedback62(a,label62);a.mark(q+'_feedback_'+str(tool62))
 details28(a,'ore_status48',join28(s14('ore_send48'),str28(read17('ore_grid48'))),True)
 ore_receipt63(a,'receipt_sent63')
 a.add(msg16(0x06002c1e,(0x06002c19,read17('ore_grid48')),(0x06002c1b,b'\x07'),(0x06002c1d,b'\x06')));a.jump(0x38,'end')
# Keep serial, UI and timeout guards from 0.45; replace the old deepest-cell loop.

def ore_warning49():
 a=IL();a.add(s14('ore_skip_warning56')+op(0x28,0x0a0000e1));a.jump(0x39,'done');a.add(b'\x16\x2a');a.mark('done');return a.finish()
methods.append((0x7ccc8,0,code(0x7ccc8),0))

def refine_drain49(a):
 q='refine_drain49';eq14(a,'serial_family47','refine_work49',q+'_owner');a.jump(0x38,q+'_done');a.mark(q+'_owner')
 num14(a,'refine_wait49');a.jump(0x39,q+'_idle')
 num14(a,'refine_ack49');a.jump(0x3a,q+'_idle')
 elapsed14(a,'refine_sent49',15,'end');save14(a,'refine_wait49',b'\x16');save14(a,'refine_halt49',b'\x17');refine_alert49(a,'refine_timeout49');serial_finish_family47(a,'refine_work49');a.jump(0x38,q+'_done')
 a.mark(q+'_idle');exists(a,4194304);a.jump(0x39,q+'_release');a.add(op(0x28,0x06004edd)+op(0x75,type18('HeroWindow')));a.jump(0x3a,'end')
 a.mark(q+'_release');save14(a,'refine_wait49',b'\x16');save14(a,'refine_ack49',b'\x16');serial_finish_family47(a,'refine_work49');a.mark(q+'_done')

ORE49_SEND_RVA=p.net.mdtables.MethodDef.rows[0x4f00-1].Rva
methods.append((ORE49_SEND_RVA,0,code(ORE49_SEND_RVA),0))
def ore_manual49():
 a=IL();exists(a,2097152);a.jump(0x39,'done');num14(a,'ore_wait48');a.jump(0x3a,'done')
 req=b'\x02'+op(0x75,type18('C2M_UseMineToolRequest_36605'));a.add(req);a.jump(0x39,'done')
 ore_text49(a,'ore_action_nonce63',s14('empty'));record_manual53(a,req)
 save14(a,'ore_grid48',req+op(0x6f,0x06002c18));save14(a,'ore_index48',req+op(0x6f,0x06002c1c));save14(a,'ore_wait48',b'\x17');save14(a,'ore_ack48',b'\x16');save14(a,'ore_sent48',now14())
 get14(a,'serial_family47');a.add(op(0x28,0x0a000290));a.jump(0x39,'done');set14(a,'serial_family47','ore_pick48');save14(a,'serial_lane47',b'\x15');save14(a,'serial_started47',now14());a.mark('done');return a.finish()

ORE49_INPUT_RVAS={0x19fac4,0x19f8c0,0x12f30c}
for rv in ORE49_INPUT_RVAS:
 if not any(x[0]==rv for x in methods):methods.append((rv,0,code(rv),0))
def ore_input49():
 a=IL();exists(a,2097152);a.jump(0x39,'done');num14(a,'ore_wait48');a.jump(0x3a,'block');num14(a,'ore_mark50');a.jump(0x39,'done');a.mark('block');a.add(b'\x2a');a.mark('done');return a.finish()
