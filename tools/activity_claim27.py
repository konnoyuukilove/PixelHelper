# Read-only discovery and server-ready reward claims; never refresh paid tasks.
ACT_ACK27={34205:'act_data27',34207:'act_claim27',34236:'act_chain27',34238:'act_chain_claim27',34240:'act_box27'}
ACK27.update(ACT_ACK27);ACK27_RVAS.update(handler14(str(v)) for v in ACT_ACK27)
ACT_TASK_LIST27=gl16(0x060014df);CHAIN_TASK_LIST27=gl16(0x06001690);ACT_BOX_LIST27=gl16(0x0600168e)
def observe_act27(rv):
 opcode=next((v for v in [34205,34236] if handler14(str(v))==rv),None)
 if not opcode:return b''
 kind=ACT_ACK27[opcode];a=IL();eq14(a,'pending',kind,'match');a.jump(0x38,'done');a.mark('match')
 if opcode==34236:a.add(b'\x04'+op(0x6f,0x06001678));num14(a,'expect_id');a.jump(0x40,'done')
 save14(a,'act_wait30',b'\x16');save14(a,'act_ready27',now14());save14(a,'act_task27',b'\x16');save14(a,'act_box_id27',b'\x16');save14(a,'act_kind27',i16(opcode))
 getter,refs,state,ident=(0x060014df,ACT_TASK_LIST27,0x060014da,0x060014d0) if opcode==34205 else (0x06001690,CHAIN_TASK_LIST27,0x0600166d,0x06001665)
 it=loop16(a,b'\x04'+op(0x6f,getter),refs,'act_tasks27','act_boxes27');a.add(it);a.jump(0x39,'act_next27');a.add(it+op(0x6f,state)+b'\x18');a.jump(0x3b,'act_task_claimed30');save14(a,'act_wait30',b'\x17');a.mark('act_task_claimed30');a.add(it+op(0x6f,state)+b'\x17');a.jump(0x40,'act_next27')
 # Repeated identical ready responses pause that item, while other rewards proceed.
 a.add(it+op(0x6f,ident));num14(a,'act_last27');a.jump(0x40,'act_take27');elapsed14(a,'act_last_at27',60,'act_next27');a.mark('act_take27');save14(a,'act_task27',it+op(0x6f,ident));a.jump(0x38,'done');a.mark('act_next27');next16(a,'act_tasks27');a.mark('act_boxes27')
 if opcode==34236:
  box=loop16(a,b'\x04'+op(0x6f,0x0600168e),ACT_BOX_LIST27,'act_boxes_loop27','done');a.add(box);a.jump(0x39,'act_box_next27');a.add(box+op(0x6f,0x0600165e)+b'\x18');a.jump(0x3b,'act_box_next27');save14(a,'act_wait30',b'\x17');a.add(b'\x04'+op(0x6f,0x06001688)+box+op(0x6f,0x0600165c));a.jump(0x44,'act_box_next27');a.add(box+op(0x6f,0x0600165a));num14(a,'act_last27');a.jump(0x40,'act_box_take27');elapsed14(a,'act_last_at27',60,'act_box_next27');a.mark('act_box_take27');save14(a,'act_box_id27',box+op(0x6f,0x0600165a));a.jump(0x38,'done');a.mark('act_box_next27');next16(a,'act_boxes_loop27')
 a.mark('done');return a.finish()
def ack_act27(rv,kind):
 a=IL();exists(a,262144);a.jump(0x39,'done');eq14(a,'pending',kind,'match');a.jump(0x38,'done');a.mark('match')
 getters={'act_chain27':0x06001678,'act_chain_claim27':0x060016a4,'act_box27':0x060016b6,'act_claim27':0x060014f1}
 if kind in getters:a.add(b'\x04'+op(0x6f,getters[kind]));num14(a,'sea_id');a.jump(0x40,'done')
 if kind=='act_claim27':a.add(b'\x04'+op(0x6f,0x060014f3));a.jump(0x39,'done');a.add(b'\x04'+op(0x6f,0x060014f3)+op(0x6f,0x060014d0));num14(a,'expect_group');a.jump(0x40,'done')
 if kind=='act_box27':a.add(b'\x04'+op(0x6f,0x060016b8));num14(a,'expect_group');a.jump(0x40,'done')
 save14(a,'service_turn',i16(4));phase16(a,18 if kind in {'act_data27','act_chain27'} else 19);set14(a,'pending','empty');note14(a,'ready');a.mark('done');return a.finish()
def activity_claim27(a):
 a.mark('ex18');activity_busy34(a,'end');manual_busy18(a,['ActivityTaskWindow','ActivityChainTaskWindow','CommonActivityTaskWindow'],'end');fresh17(a,'act_ready27',15,'act_finish27')
 num14(a,'act_task27');a.jump(0x39,'act_trybox27');save14(a,'act_last27',read17('act_task27'));save14(a,'act_last_at27',now14());num14(a,'act_kind27');a.add(i16(34236));a.jump(0x3b,'act_sendchain27')
 req16(a,'act_claim27',msg16(0x060014f0,(0x060014ed,read17('sea_id')),(0x060014ef,read17('act_task27'))),13,read17('sea_id'),read17('act_task27'))
 a.mark('act_sendchain27');req16(a,'act_chain_claim27',msg16(0x060016a3,(0x060016a0,read17('sea_id')),(0x060016a2,read17('act_task27'))),13,read17('sea_id'),read17('act_task27'))
 a.mark('act_trybox27');num14(a,'act_box_id27');a.jump(0x39,'act_finish27');save14(a,'act_last27',read17('act_box_id27'));save14(a,'act_last_at27',now14());req16(a,'act_box27',msg16(0x060016b5,(0x060016b2,read17('sea_id')),(0x060016b4,read17('act_box_id27'))),13,read17('sea_id'),read17('act_box_id27'))
 a.mark('act_finish27');activity_finish30(a,'tasks');step16(a,13)
 a.mark('ex19');activity_busy34(a,'end');num14(a,'act_kind27');a.add(i16(34236));a.jump(0x3b,'act_rechain27');req16(a,'act_data27',auto_action25('detail',read17('sea_id'),msg16(0x060014cf,(0x060014cc,read17('sea_id')))),13,read17('sea_id'))
 a.mark('act_rechain27');req16(a,'act_chain27',auto_action25('detail',read17('sea_id'),msg16(0x060014cf,(0x060014cc,read17('sea_id')))),13,read17('sea_id'))
