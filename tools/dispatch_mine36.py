def mine_row_audit36(a,it):
 q='mine_row36_'+str(len(a.code));a.add(it+op(0x6f,0x06002fa6));a.jump(0x39,q)
 vals=[getter28(it+op(0x6f,0x06002fa6),0x06002f8d),getter28(it,0x06002fa8),getter28(it,0x06002fac),getter28(it,0x06002fae),getter28(it+op(0x6f,0x06002fa6),0x06002f99)]
 parts=[s14('mine_row36')]
 for v in vals:parts +=[s14('diag28_sep'),v]
 details28(a,'why_mine28',join28(*parts),True);a.mark(q)
_req_before36=req19
def req19(a,kind,code,n):
 if kind=='mine_self':save14(a,'mine_scan_until36',now14()+i16(90)+b'\x58')
 return _req_before36(a,kind,code,n)
_wake_before36=wake30
def wake30(a):
 _wake_before36(a);q='mine_lane36_'+str(len(a.code));num14(a,'extra_phase');a.add(i16(7));a.jump(0x3f,q);num14(a,'extra_phase');a.add(i16(10));a.jump(0x3c,q);a.add(now14());num14(a,'mine_scan_until36');a.jump(0x41,q);save14(a,'service_turn',i16(2));a.mark(q)
