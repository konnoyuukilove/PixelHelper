# Activity data requests are silent only when their concrete identifier is owned.
ACTIVITY25_MANUAL={0xe3cc:'list',0xe683:'detail'}
LE25=fl16(0x400387c);LA25=fl16(0x4003892)
def owner_key25(kind,ident):return s14('activity_owner_'+kind+'25')+ident+op(0x8c,0x01000183)+op(0x6f,0x0a0000ec)+op(0x28,0x0a0001cf)
def auto_activity25(a,kind,ident,action):
 a.add(owner_key25(kind,ident)+s14('one25')+op(0x28,0x06004ec1));save14(a,'activity_sending25',b'\x17');a.add(action);save14(a,'activity_sending25',b'\x16')
def auto_action25(kind,ident,action):
 a=IL();auto_activity25(a,kind,ident,action);return a.finish()
def manual_setter25(rv):
 if rv not in ACTIVITY25_MANUAL:return b''
 a=IL();num14(a,'activity_sending25');a.jump(0x3a,'done');a.add(owner_key25(ACTIVITY25_MANUAL[rv],b'\x03')+s14('empty')+op(0x28,0x06004ec1));a.mark('done');return a.finish()
def activity_ui25(rv):
 cases={handler14('34203'):('list',0x060014c4),handler14('34231'):('detail',0x06001625),handler14('34258'):('detail',0x06001793),handler14('34236'):('detail',0x06001678)}
 if rv not in cases:return b''
 kind,getter=cases[rv];a=IL();save14(a,'reply_bg',b'\x16');a.add(owner_key25(kind,b'\x04'+op(0x6f,getter))+op(0x28,0x06004ec0)+s14('one25')+op(0x28,0x0a000085));a.jump(0x39,'done');save14(a,'reply_bg',b'\x17');a.mark('done');return a.finish()
def scan_activity25(a):
 # Entry order comes from login data; each real reply owns only its own entry.
 a.mark('ex12');activity_busy34(a,'end');skip30(a,'catalog',(16,'phase'));manual_busy18(a,['ActivityWindow','ChainPackWindow','ActivityVoyageWindow','ActivitySailWindow','ActivityTaskWindow','ActivityChainTaskWindow','CommonActivityTaskWindow'],'end');a.add(now14());num14(a,'activity_due25');a.jump(0x3f,'cycle_done')
 num14(a,'entry_index');a.jump(0x3a,'catalog_started30');save14(a,'catalog_wait30',b'\x16');a.mark('catalog_started30');entries=A16+op(0x7b,0x400387c);a.add(entries);a.jump(0x39,'activity_finish25');num14(a,'entry_index');a.add(entries+op(0x6f,LE25[0]));a.jump(0x3c,'activity_finish25')
 item=entries+read17('entry_index')+op(0x6f,LE25[1]);a.add(item);a.jump(0x39,'activity_skip25');save14(a,'activity_entry25',item+op(0x6f,0x06001463));inc14(a,'entry_index');save14(a,'module_index',b'\x16')
 req16(a,'activity_list',auto_action25('list',read17('activity_entry25'),msg16(0x0600147d,(0x0600147a,read17('activity_entry25')))),12,read17('activity_entry25'))
 a.mark('activity_skip25');inc14(a,'entry_index');step16(a,12)
 a.mark('activity_finish25');num14(a,'catalog_wait30');a.jump(0x3a,'catalog_waiting30');complete30(a,'catalog');a.jump(0x38,'catalog_end30');a.mark('catalog_waiting30');wait30(a,'catalog');a.mark('catalog_end30');save14(a,'entry_index',b'\x16');save14(a,'activity_due25',now14()+i16(120)+b'\x58');step16(a,16)
 a.mark('ex13');activity_busy34(a,'end');manual_busy18(a,['ActivityWindow','ChainPackWindow','ActivityVoyageWindow','ActivitySailWindow','ActivityTaskWindow','ActivityChainTaskWindow','CommonActivityTaskWindow'],'end');a.add(A16+op(0x6f,0x060059db));num14(a,'activity_entry25');a.jump(0x40,'activity_next25')
 activities=A16+op(0x7b,0x4003892);a.add(activities);a.jump(0x39,'activity_next25');num14(a,'module_index');a.add(activities+op(0x6f,LA25[0]));a.jump(0x3c,'activity_next25')
 row=activities+read17('module_index')+op(0x6f,LA25[1]);inc14(a,'module_index');row=activities+read17('module_index')+b'\x17\x59'+op(0x6f,LA25[1]);a.add(row);a.jump(0x39,'activity_scan_next25');activity_audit28(a,row);a.add(row+op(0x6f,0x060014a4)+b'\x17');a.jump(0x3b,'activity_scan_next25')
 # Use the actual prefab/title, never a red dot or a paid-pack heuristic.
 for getter in [0x06001480,0x06001488]:
  word=row+op(0x6f,getter);q='activity_text25_'+str(getter);a.add(word+op(0x28,0x0a000290));a.jump(0x3a,q)
  for key in ['voyage25','sail','Sail','sea_title']:a.add(word+op(0x6f,LOWER28_TOKEN)+s14(key)+op(0x6f,LOWER28_TOKEN)+op(0x6f,CONTAINS16));a.jump(0x3a,'activity_sea25')
  for key in ['chainpack25','chainpack_lower25','chainpack_flat25','pack_title']:a.add(word+op(0x6f,LOWER28_TOKEN)+s14(key)+op(0x6f,LOWER28_TOKEN)+op(0x6f,CONTAINS16));a.jump(0x3a,'activity_chain25')
  
  for key in ['act_chain_word27','act_chain_lower27','act_chain_title27']:a.add(word+op(0x6f,LOWER28_TOKEN)+s14(key)+op(0x6f,LOWER28_TOKEN)+op(0x6f,CONTAINS16));a.jump(0x3a,'activity_chain_task27')
  for key in ['act_task_word27','act_task_common27']:a.add(word+op(0x6f,LOWER28_TOKEN)+s14(key)+op(0x6f,LOWER28_TOKEN)+op(0x6f,CONTAINS16));a.jump(0x3a,'activity_task27')
  a.mark(q)
 a.jump(0x38,'activity_scan_next25')
 for label,kind in [('activity_sea25','sea_data'),('activity_chain25','chain_data'),('activity_chain_task27','act_chain27'),('activity_task27','act_data27')]:
  a.mark(label);dynamic_guard30(a,row+op(0x6f,0x0600147e),'activity_scan_finished30');save14(a,'sea_id',row+op(0x6f,0x0600147e));a.add(A16+read17('sea_id')+op(0x6f,0x060059a6));req16(a,kind,auto_action25('detail',read17('sea_id'),msg16(0x060014cf,(0x060014cc,read17('sea_id')))),13,read17('sea_id'))
 a.mark('activity_scan_next25');save14(a,'catalog_wait30',b'\x17');a.mark('activity_scan_finished30');step16(a,13);a.mark('activity_next25');step16(a,12)
for rv in ACTIVITY25_MANUAL:
 assert not any(x[0]==rv for x in methods)
 methods.append((rv,0,code(rv),0))
