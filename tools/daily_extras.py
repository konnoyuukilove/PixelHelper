# v16: background claims through original protocols, sharing the AFK/friend request lock.
def i16(n):return op(0x20,n)
def inst16(name):
 idx=next(j+1 for j,t in enumerate(p.net.mdtables.TypeDef.rows) if str(t.TypeName)==name)
 refs=[0x0a000001+j for j,m in enumerate(p.net.mdtables.MemberRef.rows) if str(m.Name)=='get_Instance' and m.Class.table.name=='TypeSpec' and m.Class.row.Signature.value.endswith(b'\x12'+compressed(idx<<2))]
 assert refs,name
 return op(0x28,refs[0])
def list16(sig):
 refs={str(m.Name):0x0a000001+j for j,m in enumerate(p.net.mdtables.MemberRef.rows) if m.Class.table.name=='TypeSpec' and m.Class.row.Signature.value==sig}
 refs.update(globals().get('ADDED_LIST_REFS18',{}).get(sig,{}))
 assert 'get_Count' in refs and 'get_Item' in refs,sig.hex()
 return refs['get_Count'],refs['get_Item']
def fl16(token):return list16(p.net.mdtables.Field.rows[(token&0xffffff)-1].Signature.value[1:])
def gl16(token):
 sig=p.net.mdtables.MethodDef.rows[(token&0xffffff)-1].Signature.value;assert sig[:2]==b'\x20\x00'
 return list16(sig[2:])
M16=inst16('MonthSignUpData');S16=inst16('ShopData');T16=inst16('TaskData');P16=inst16('PassportData');C16=inst16('CommonPassData');A16=inst16('ActivityData');H16=inst16('ChainPackData');HC16=inst16('ChainPackController')
LT16=fl16(0x4003fe2);LG16=gl16(0x06000a8c);LD16=fl16(0x4003f9e);LS16=fl16(0x4003fa7);LP16=fl16(0x4003f08);LGR16=gl16(0x06002d47);LPT16=gl16(0x06002d1d);LR16=gl16(0x06002d49);LE16=fl16(0x400387c);LA16=fl16(0x4003892);LM16=fl16(0x4003a6a);LW16=gl16(0x06002d28)
assert p.net.mdtables.Field.rows[0x3ab0-1].Signature.value==p.net.mdtables.Field.rows[0x3f08-1].Signature.value
EXTRA16_ACK={35102:'month_data',35104:'month',32002:'task_data',32004:'task_daily',32006:'task_week',32008:'task_main',31806:'shop_data',31808:'shop_diamond',31813:'shop_gift',31816:'shop_special',31829:'shop_supply',36803:'pass_open',36805:'pass_data',36813:'pass_task',36815:'pass_reward',38102:'common_list',38702:'common_data',38710:'common_reward',38002:'arena_data',38010:'arena_reward',34203:'activity_list',34231:'sea_data',34233:'sea',34235:'sea_box',34258:'chain_data',34260:'chain'}
EXTRA16_QUERIES={'month_data','task_data','shop_data','pass_open','pass_data','common_list','common_data','arena_data','activity_list','sea_data','chain_data'}
NEXT16={'month_data':1,'task_data':3,'shop_data':5,'pass_open':7,'pass_data':7,'common_list':9,'common_data':9,'arena_data':11,'activity_list':13,'sea_data':14,'chain_data':17,'task_daily':2,'task_week':2,'task_main':2,'task_box82':2,'sea':14,'sea_box':14,'chain':17}
def phase16(a,n):save14(a,'phase',i16(n))
def step16(a,n):phase16(a,n);a.jump(0x38,'ex'+str(n))
def req16(a,kind,action,recover,id=b'\x16',group=b'\x16',subtype=b'\x16'):
 serial_guard47(a,kind)
 cadence29(a,kind);save14(a,'recover',i16(recover));save14(a,'expect_id',id);save14(a,'expect_group',group);save14(a,'expect_type',subtype);set14(a,'pending',kind);save14(a,'sent',now14());note14(a,kind+'_status');log(a,'DAILY14_REQUEST');a.add(quiet_action27(kind,action));a.jump(0x38,'end')
def msg16(ctor,*fields):
 code=op(0x73,ctor)
 for setter,value in fields:code+=b'\x25'+value+op(0x6f,setter)
 return code+op(0x28,0x06004f00)
def loop16(a,base,refs,label,done,local=0):
 a.add(base);a.jump(0x39,done);a.add(b'\x16'+bytes([0x0a+local]));a.mark(label);a.add(base+op(0x6f,refs[0])+bytes([0x06+local]));a.jump(0x3e,done)
 return base+bytes([0x06+local])+op(0x6f,refs[1])
def next16(a,label,local=0):a.add(bytes([0x06+local])+b'\x17\x58'+bytes([0x0a+local]));a.jump(0x38,label)
def info16(common=False):return (C16+op(0x7b,0x4003aae)) if common else P16+op(0x7b,0x4003f09)
def reward16(a,common,kind,recover,label=None):
 info=info16(common);lv=0x0600333e if common else 0x06002d37;senior=0x0600334a if common else 0x06002d43;getter=0x0600334e if common else 0x06002d49
 q=(label or kind)+'_loop';done=q+'_done';it=loop16(a,info+op(0x6f,getter),LR16,q,done)
 a.add(it);a.jump(0x39,q+'_next');a.add(it+op(0x6f,0x06002d24)+info+op(0x6f,lv));a.jump(0x43,q+'_unlocked30');
 if common or kind=='arena_reward':save14(a,'waiting30_'+('arena' if kind=='arena_reward' else 'common'),b'\x17')
 a.jump(0x38,q+'_next');a.mark(q+'_unlocked30')
 a.add(it+op(0x6f,0x06002d26));a.jump(0x3a,q+'_senior');nr=it+op(0x6f,0x06002d28);a.add(nr);a.jump(0x39,q+'_senior');a.add(nr+op(0x6f,LW16[0]));a.jump(0x3a,q+'_receive')
 a.mark(q+'_senior');a.add(info+op(0x6f,senior));a.jump(0x39,q+'_next');a.add(it+op(0x6f,0x06002d2a));a.jump(0x3a,q+'_next');sr=it+op(0x6f,0x06002d2c);a.add(sr);a.jump(0x39,q+'_next');a.add(sr+op(0x6f,LW16[0]));a.jump(0x39,q+'_next');a.mark(q+'_receive')
 id=info+op(0x6f,0x06003338 if common else 0x06002d31);ctor,setter=(0x06003399,0x06003398) if kind=='arena_reward' else (0x06003913,0x06003912) if common else (0x06002de1,0x06002de0)
 req16(a,kind,msg16(ctor,(setter,id)),recover,id);a.mark(q+'_next');next16(a,q);a.mark(done)
def extras16(a):
 num14(a,'park27_sent');a.jump(0x39,'extras_unpark27');eq14(a,'park27_pending','chain_data','end');a.mark('extras_unpark27')
 manual_busy18(a,['PassWindow','CommonPassWindow','PassTypeWindow','ArenaPassWindow'],'end')
 for n in range(20):num14(a,'phase');a.add(i16(n));a.jump(0x3b,'ex'+str(n))
 phase16(a,0);a.jump(0x38,'end')
 a.mark('ex0');elapsed14(a,'cycle_at',300,'end');save14(a,'cycle_at',now14());req16(a,'month_data',send14(0x0600229b),2)
 a.mark('ex1');skip30(a,'month',(2,'phase'));a.add(M16+op(0x7b,0x4003ea1)+M16+op(0x7b,0x4003ea2));a.jump(0x3e,'month_done');req16(a,'month',send14(0x060022a7),2);a.mark('month_done');complete30(a,'month');step16(a,2)
 a.mark('ex2');req16(a,'task_data',send14(0x06000b3e),4)
 a.mark('ex3');skip30(a,'tasks',(4,'phase'))
 for j,(field,ctor,setter,kind) in enumerate([(0x4003fe2,0x06000b6c,0x06000b6b,'task_daily'),(0x4003fe4,0x06000b76,0x06000b75,'task_week'),(0x4003fe9,0x06000b84,0x06000b83,'task_main')]):
  q='task'+str(j);it=loop16(a,T16+op(0x7b,field),LT16,q,q+'_done');a.add(it);a.jump(0x39,q+'_next');a.add(it+op(0x6f,0x06000b43)+b'\x17');a.jump(0x3b,q+'_normal68')
  if kind in ['task_daily','task_main']:ad_task68(a,it,kind,q+'_next')
  a.jump(0x38,q+'_next');a.mark(q+'_normal68');id=it+op(0x6f,0x06000b3f);claim_guard82(a,kind,id,q+'_next');req16(a,kind,msg16(ctor,(setter,id)),4,id);a.mark(q+'_next');next16(a,q);a.mark(q+'_done')
 task_boxes82(a);tasks_end30(a);step16(a,4)
 a.mark('ex4');req16(a,'shop_data',msg16(0x060009f3,(0x060009f2,b'\x16')),6)
 a.mark('ex5');skip30(a,'shop',(6,'phase'));a.add(S16+op(0x7b,0x4003fa9));a.jump(0x3a,'gifts');req16(a,'shop_special',send14(0x06000ad5),6);a.mark('gifts')
 for typ,field in [(1,0x4003fa4),(2,0x4003fa5),(3,0x4003fa6)]:
  q='gift'+str(typ);info=S16+op(0x7b,field);a.add(info);a.jump(0x39,q+'_done');it=loop16(a,info+op(0x6f,0x06000a8c),LG16,q,q+'_done');a.add(it);a.jump(0x39,q+'_next');a.add(it+op(0x6f,0x06000a85));a.jump(0x39,q+'_next');a.add(it+op(0x6f,0x06000a81)+it+op(0x6f,0x06000a83));a.jump(0x41,q+'_next');id=it+op(0x6f,0x06000a79)
  req16(a,'shop_gift',msg16(0x06000ac4,(0x06000abd,i16(typ)),(0x06000abf,id),(0x06000ac1,info+op(0x6f,0x06000a90)),(0x06000ac3,b'\x17')),6,id,i16(typ));a.mark(q+'_next');next16(a,q);a.mark(q+'_done')
 a.add(op(0x28,0x0a0004bb)+op(0x6f,0x060051a1));a.jump(0x39,'shop_done');it=loop16(a,S16+op(0x7b,0x4003fa7),LS16,'supply','supply_done');a.add(it);a.jump(0x39,'supply_next');a.add(it+op(0x6f,0x06000a74)+it+op(0x6f,0x06000a76));a.jump(0x41,'supply_next');req16(a,'shop_supply',send14(0x06000b0c),6);a.mark('supply_next');next16(a,'supply');a.mark('supply_done')
 it=loop16(a,S16+op(0x7b,0x4003f9e),LD16,'diamond','shop_done');a.add(it);a.jump(0x39,'diamond_next');a.add(it+op(0x6f,0x06000a00));a.jump(0x3a,'diamond_next');a.add(it+op(0x6f,0x060009fe));a.jump(0x39,'diamond_next');a.add(it+op(0x6f,0x060009fc)+it+op(0x6f,0x060009fe));a.jump(0x41,'diamond_next');id=it+op(0x6f,0x060009f4);cfg=id+op(0x8c,0x01000183)+op(0x6f,0x0a0000ec)+op(0x28,0x2b000414);a.add(cfg);a.jump(0x39,'diamond_next');a.add(cfg+op(0x7b,0x04000103)+b'\x17');a.jump(0x40,'diamond_next');req16(a,'shop_diamond',msg16(0x06000a97,(0x06000a96,id)),6,id);a.mark('diamond_next');next16(a,'diamond');a.mark('shop_done');a.add(op(0x28,0x0a0004bb)+op(0x6f,0x060051a1));a.jump(0x39,'shop_blocked30');complete30(a,'shop');a.jump(0x38,'shop_finished30');a.mark('shop_blocked30');wait30(a,'shop');a.mark('shop_finished30');step16(a,6)
 a.mark('ex6');num14(a,'category');a.jump(0x3a,'pass_started30');save14(a,'waiting30_pass',b'\x16');a.mark('pass_started30');num14(a,'category');a.add(b'\x1a');a.jump(0x3c,'categories_done')
 for index,value in enumerate([0,101,103,104]):
  num14(a,'category');a.add(i16(index));a.jump(0x40,'cat_next'+str(index));a.add(P16+b'\x16'+op(0x7d,0x4003f06));save14(a,'pass_index',b'\x16');req16(a,'pass_open',msg16(0x06002d63,(0x06002d62,i16(value))),8,group=i16(value));a.mark('cat_next'+str(index))
 a.mark('categories_done');checked_end30(a,'pass');step16(a,8)
 a.mark('ex7');skip30(a,'pass',(8,'phase'));base=P16+op(0x7b,0x4003f08);a.add(base);a.jump(0x39,'next_category');num14(a,'pass_index');a.add(base+op(0x6f,LP16[0]));a.jump(0x3c,'next_category');iditem=base+s14('pass_index')+op(0x28,0x06004ec0)+op(0x28,0x0a00017f)+op(0x6f,LP16[1]);id=iditem+op(0x6f,0x06002d54);a.add(iditem);a.jump(0x39,'next_pass');info=info16();a.add(info);a.jump(0x39,'pass_load');a.add(info+op(0x6f,0x06002d31)+id);a.jump(0x3b,'pass_ready');a.mark('pass_load');req16(a,'pass_data',msg16(0x06002d6f,(0x06002d6e,id)),8,id);a.mark('pass_ready')
 group=loop16(a,info+op(0x6f,0x06002d47),LGR16,'groups','pass_rewards');a.add(group);a.jump(0x39,'group_next');task=loop16(a,group+op(0x6f,0x06002d1d),LPT16,'ptasks','group_next',1);a.add(task);a.jump(0x39,'ptask_next');a.add(task+op(0x6f,0x06002d12)+b'\x17');a.jump(0x40,'ptask_known30');save14(a,'waiting30_pass',b'\x17');a.mark('ptask_known30');a.add(task+op(0x6f,0x06002d12)+b'\x16');a.jump(0x40,'ptask_next');tid=task+op(0x6f,0x06002d10);gtype=group+op(0x6f,0x06002d1b)
 req16(a,'pass_task',msg16(0x06002dc9,(0x06002dc4,id),(0x06002dc6,tid),(0x06002dc8,gtype)),8,tid,id,gtype);a.mark('ptask_next');next16(a,'ptasks',1);a.mark('group_next');next16(a,'groups');a.mark('pass_rewards');reward16(a,False,'pass_reward',8);a.mark('next_pass');inc14(a,'pass_index');a.jump(0x38,'end');a.mark('next_category');inc14(a,'category');step16(a,6)
 a.mark('ex8');save14(a,'waiting30_common',b'\x16');save14(a,'common_index',b'\x16');save14(a,'loaded_common',b'\x16');req16(a,'common_list',send14(0x060033a6),10)
 a.mark('ex9');skip30(a,'common',(10,'phase'));base=C16+op(0x7b,0x4003ab0);a.add(base);a.jump(0x39,'common_done');num14(a,'common_index');a.add(base+op(0x6f,LP16[0]));a.jump(0x3c,'common_done');it=base+s14('common_index')+op(0x28,0x06004ec0)+op(0x28,0x0a00017f)+op(0x6f,LP16[1]);a.add(it);a.jump(0x39,'common_next');id=it+op(0x6f,0x06002d54);info=info16(True);num14(a,'loaded_common');a.add(id);a.jump(0x40,'common_load');a.add(info);a.jump(0x39,'common_load');a.add(info+op(0x6f,0x06003338)+id);a.jump(0x3b,'common_ready');a.mark('common_load');req16(a,'common_data',msg16(0x060038d9,(0x060038d8,id)),10,id);a.mark('common_ready');reward16(a,True,'common_reward',10);a.mark('common_next');save14(a,'loaded_common',b'\x16');inc14(a,'common_index');a.jump(0x38,'end');a.mark('common_done');checked_end30(a,'common');step16(a,10)
 a.mark('ex10');save14(a,'waiting30_arena',b'\x16');req16(a,'arena_data',send14(0x0600335f),12)
 a.mark('ex11');skip30(a,'arena',(12,'phase'));a.add(info16(True));a.jump(0x39,'arena_done');reward16(a,True,'arena_reward',12);a.mark('arena_done');checked_end30(a,'arena');save14(a,'entry_index',b'\x16');step16(a,12)
 scan_activity25(a)
 a.mark('ex14');a.add(A16+op(0x6f,0x060059a5));num14(a,'sea_id');a.jump(0x40,'sea_done');a.add(A16+op(0x6f,0x06005a01)+now14()+b'\x6a');a.jump(0x3e,'sea_done');a.add(A16+op(0x6f,0x06005a43));a.jump(0x39,'sea_draw');a.add(A16+op(0x6f,0x06005a3b)+A16+op(0x6f,0x06005a43));a.jump(0x44,'sea_draw');id=A16+op(0x6f,0x060059a5);claim_guard82(a,'sea_box',id,'sea_draw');req16(a,'sea_box',msg16(0x06001652,(0x06001651,id)),15,id);a.mark('sea_draw');a.add(A16+op(0x6f,0x06005a3f));a.jump(0x39,'sea_done');req16(a,'sea',msg16(0x06001642,(0x06001641,id)),15,id);a.mark('sea_done');activity_finish30(a,'sea');step16(a,15)
 a.mark('ex15');step16(a,13)
 a.mark('ex16');save14(a,'cycle_at',now14());save14(a,'category',b'\x16');phase16(a,0);a.jump(0x38,'end')
 a.mark('ex17');a.add(H16+op(0x7b,0x4003a68));num14(a,'sea_id');a.jump(0x40,'chain_done');a.add(H16+op(0x7b,0x4003a69)+b'\x16'+op(0x28,0x06004f0b));a.jump(0x43,'chain_done');module=loop16(a,H16+op(0x7b,0x4003a6a),LM16,'mods','chain_done');a.add(module);a.jump(0x39,'mod_next');a.add(module+op(0x6f,0x06001776)+b'\x16'+op(0x28,0x06004f0b));a.jump(0x43,'mod_next');pack=HC16+module+op(0x6f,0x0600178c)+op(0x6f,0x06004f7b);a.add(pack);a.jump(0x39,'mod_next');a.add(pack+op(0x6f,0x0600176b)+op(0x28,0x0a000290));a.jump(0x39,'mod_next');a.add(pack+op(0x6f,0x0600176d)+b'\x18');a.jump(0x3b,'mod_next');pid=pack+op(0x6f,0x06001769);claim_guard82(a,'chain',pid,'mod_next');mid=module+op(0x6f,0x06001774);req16(a,'chain',msg16(0x060017a2,(0x0600179d,H16+op(0x7b,0x4003a68)),(0x0600179f,pid),(0x060017a1,mid)),15,pid,mid);a.mark('mod_next');next16(a,'mods');a.mark('chain_done');activity_finish30(a,'chain');step16(a,15)
 activity_claim27(a);a.mark('cycle_done');serial_quiet47(a);step16(a,16)
def ack16(kind):
 a=IL();exists(a,262144);a.jump(0x39,'end');eq14(a,'pending',kind,'matched');a.jump(0x38,'end');a.mark('matched')
 getters={'task_box82':0x06000bad,'task_daily':0x06000b6d,'task_week':0x06000b77,'task_main':0x06000b85,'pass_reward':0x06002de2,'common_reward':0x06003914,'arena_reward':0x0600339a,'pass_task':0x06002dcc,'activity_list':0x060014c4,'sea_data':0x06001625,'sea':0x06001643,'sea_box':0x06001653,'chain_data':0x06001793,'chain':0x060017a5};value=b'\x04'+op(0x6f,getters[kind]) if kind in getters else None
 for target,getinfo,getid in [('pass_data',0x06002d70,0x06002d31),('common_data',0x060038da,0x06003338),('shop_diamond',0x06000a98,0x060009f4),('shop_gift',0x06000ac7,0x06000a79)]:
  if kind==target:
   info=b'\x04'+op(0x6f,getinfo);a.add(info);a.jump(0x39,'end');value=info+op(0x6f,getid)
 for target,getter in [('shop_gift',0x06000ac5),('pass_open',0x06002d68),('pass_task',0x06002dca),('chain',0x060017a7)]:
  if kind==target:a.add(b'\x04'+op(0x6f,getter));num14(a,'expect_group');a.jump(0x40,'end')
 if kind=='pass_task':a.add(b'\x04'+op(0x6f,0x06002dce));num14(a,'expect_type');a.jump(0x40,'end')
 if value:a.add(value);num14(a,'expect_id');a.jump(0x40,'end')
 if kind=='common_data':a.add(s14('loaded_common'));get14(a,'expect_id');a.add(op(0x28,0x06004ec1))
 if kind in NEXT16:phase16(a,NEXT16[kind])
 set14(a,'pending','empty');save14(a,'recover',b'\x16');note14(a,'ready');a.mark('end');return a.finish()
