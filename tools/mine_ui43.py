# Use exactly the native mine Btn_embattle path: rival data request -> native
# EmbattleWindow initialization -> native one-key button -> native confirm.
# No synthetic 37307 or RPC task is submitted by the daily worker.
RPC42_EH={}
RPC42_MANIFEST={'disabled':True,'reason':'native background rival query and Send(message,37308); no CallCommand task'}
_req_old43=req19
_req_base43=_req_before41
def req19(a,kind,action,n):
 if kind!='mine_snatch':return _req_old43(a,kind,action,n)
 # Verified entry requires a foreground window: defer instead of opening it.
 save14(a,'mine_ui43',b'\x16');save14(a,'mine_sent_at',b'\x16');save14(a,'mine_hold34',b'\x16');save14(a,'mine_scan_until36',b'\x16')
 save14(a,'mine_retry_at',now14()+i16(300)+b'\x58');set14(a,'rpc_state42','empty')
 details28(a,'why_mine28',join28(s14('mine_open43'),str28(read64_19('mine_target'),'Int64')),True)
 stage19(a,0);serial_finish_family47(a,'mine_self');a.jump(0x38,'end')

def mine_guard43(a,end,init=False):
 exists(a,262144);a.jump(0x39,end)
 a.add(b'\x02'+op(0x75,0x0200106a));a.jump(0x39,end)
 a.add(b'\x02'+op(0x7b,0x0a000448));a.jump(0x3a,end)
 a.add(b'\x02'+op(0x7b,0x0a001360)+op(0xa5,0x01000183)+i16(9));a.jump(0x40,end)
 num14(a,'mine_sent_at');a.jump(0x39,end)
 a.add(now14());num14(a,'mine_sent_at');a.add(b'\x59'+i16(15));a.jump(0x3c,end)
 a.add(MC19+op(0x6f,0x060060f2)+read64_19('mine_sent_target'));a.jump(0x40,end)
 eq14(a,'pending','mine_snatch',end+'_owned');eq14(a,'park27_pending','mine_snatch',end+'_owned');a.jump(0x38,end);a.mark(end+'_owned')
 if not init:
  a.add(op(0x28,0x06004edd)+b'\x02'+op(0x28,0x0a000051));a.jump(0x39,end)

def mine_timer43(a):
 a.add(i16(650)+b'\x6a\x02\xfe\x06'+struct.pack('<I',0x06006e29)+op(0x73,0x0a0000ab)+op(0x28,0x06004eee)+b'\x26')

def mine_init43():
 a=IL();mine_guard43(a,'end43',True)
 num14(a,'mine_ui43');a.add(b'\x17');a.jump(0x40,'end43')
 save14(a,'mine_ui43',b'\x18');mine_timer43(a)
 a.mark('end43');a.add(b'\x2a');return a.finish()

def mine_relay43():
 a=IL();mine_guard43(a,'end43')
 num14(a,'mine_ui43');a.add(b'\x18');a.jump(0x3b,'auto43')
 num14(a,'mine_ui43');a.add(b'\x19');a.jump(0x40,'end43')
 # Claim before native confirm so its 1s unlock callback cannot repeat a battle.
 save14(a,'mine_ui43',b'\x1a');set14(a,'rpc_state42','mine_native_sent43')
 eq14(a,'pending','mine_snatch','normal43');save14(a,'park27_sent',now14());a.jump(0x38,'start43')
 a.mark('normal43');save14(a,'sent',now14())
 a.mark('start43');details28(a,'why_mine28',s14('mine_start43'),True)
 a.add(b'\x02\x14\x14'+op(0x28,0x06006df5));a.jump(0x38,'end43')
 a.mark('auto43');save14(a,'mine_ui43',b'\x19')
 details28(a,'why_mine28',s14('mine_auto43'),True)
 a.add(b'\x02\x14\x14'+op(0x28,0x06006dfb));mine_timer43(a)
 a.mark('end43');return a.finish()

# Retain native initialization and native unlock before guarded continuations.
native_init43=code(0xf09fc);assert native_init43[-1]==0x2a
assert not any(rv==0xf09fc for rv,_,_,_ in methods)
methods.append((0xf09fc,262144,native_init43[:-1]+b'\x00'+mine_init43(),0))
native_timer43=code(0xf503f);prefix43=native_timer43[:-1]+b'\x00'
methods[:]=[(rv,bit,prefix43+mine_relay43()+changed[len(prefix43):],shift) if rv==0xf503f else (rv,bit,changed,shift) for rv,bit,changed,shift in methods]
for token in [0x06006dfb,0x06006df5]:
 row=p.net.mdtables.MethodDef.rows[(token&0xffffff)-1].struct
 at=row.get_field_absolute_offset('Flags')-metaoff+MD_SHIFT34
 struct.pack_into('<H',meta,at,(struct.unpack_from('<H',meta,at)[0]&~7)|6)
