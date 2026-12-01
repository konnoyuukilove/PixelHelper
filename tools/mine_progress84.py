# A sweep must visit every eligible friend even if the first targets time out.
# The 300-second retry cooldown alone is not a sweep cursor: after slow cycles
# it expires before we get past the same bottom two targets. Keep per-target
# sweep identity across own-slot reconciliation and refreshed/reordered lists.
def mine_pass_start84(a):
 q='mine_pass_start84_'+str(len(a.code));num14(a,'mine_pass84');a.jump(0x3a,q)
 save14(a,'mine_pass84',now14());a.mark(q)
def mine_seen_key84():
 return s14('mine_seen84')+str28(op(0x28,0x0a0003f1)+op(0x7b,0x4003f46),'Int64')+s14('diag28_sep')+op(0x28,0x0a0001cf)+op(0x28,0x0a0001cf)+s14('mine_target')+op(0x28,0x06004ec0)+op(0x28,0x0a0001cf)
def mine_pass_candidate84(a):
 mine_pass_start84(a)
 q='mine_candidate84_'+str(len(a.code));v=mine_seen_key84()+op(0x28,0x06004ec0)
 a.add(v+op(0x28,0x0a000290));a.jump(0x3a,q)
 a.add(v+op(0x28,0x0a00017f));num14(a,'mine_pass84');a.jump(0x3c,'mine_scan29')
 a.mark(q);a.add(mine_seen_key84()+read17('mine_pass84')+op(0x8c,0x0100014a)+op(0x6f,0x0a0000ec)+op(0x28,0x06004ec1))
def mine_submit_audit84(a):
 details28(a,'why_mine28',join28(s14('mine_submit84'),str28(read64_19('mine_target'),'Int64'),s14('diag28_sep'),str28(read17('mine_pass84'),'Int32'),s14('diag28_sep'),str28(read17('mine_slots'),'Int32'),s14('diag28_sep'),str28(MC19+op(0x6f,0x06006112))),True)

def mine_pass_finish84(a):
 # mine_done is also reached on stale/missing snapshots or a cadence guard.
 # Those are a pause, not end-of-list, and must not erase traversal progress.
 q='mine_pass_finish84_'+str(len(a.code));num14(a,'mine_slots');a.add(i16(3));a.jump(0x3c,q+'_clear')
 num14(a,'mine_ready');a.jump(0x39,q+'_done')
 base=MC19+op(0x6f,0x0600612e);a.add(base);a.jump(0x39,q+'_done')
 num14(a,'mine_offset');a.add(base+op(0x6f,LFR19[0]));a.jump(0x3f,q+'_done')
 a.mark(q+'_clear');save14(a,'mine_pass84',b'\x16');a.mark(q+'_done')
