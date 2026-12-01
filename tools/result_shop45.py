# v43: XwarResultWindow is the pictured damage/rank/challenge-reward page.
# Its InitUI, PlayScrollAni and PlayGetRewardAni only present rewards already
# stored by the battle handlers. Do not start asynchronous UI work then dispose
# the view underneath it. Retain OnInit's data preparation and native OnDispose.
native45=code(0x162654)
assert native45[-7:]==b'\x02'+op(0x28,0x0600793c)+b'\x2a'
a45=IL();main_log21(a45,'shop_close45')
methods.append((0x162654,64,native45[:-7]+a45.finish()+close_later()+b'\x2a',0))

def shop_log45(a,label,bid45=None,typ45=None,qty45=None):
 parts=[s14(label)]
 if typ45 is not None:parts += [str28(i16(typ45)),s14('diag28_sep')]
 if bid45 is not None:parts += [str28(bid45)]
 if qty45 is not None:parts += [s14('diag28_sep'),str28(qty45,'Int32')]
 details28(a,'why_shop45',join28(*parts),True)

def town_stale45(a,feature,query_phase):
 # A stale cache or another manual shop response does not prove sold out.
 shop_log45(a,'shop_wait45');save14(a,'town_ready',b'\x16')
 save14(a,'done30_'+feature,b'\x16');wait30(a,feature,5);stage17(a,query_phase)

def town_finish45(a,feature):
 # Native GuildData stores the server countdown as an absolute local endpoint.
 # Recheck stock/locks at most one hour later, earlier at server refresh.
 save14(a,'shop_due45',now14()+i16(3600)+b'\x58')
 q='shop_deadline45_'+str(len(a.code));due=G17+op(0x6f,0x06005f2c)+b'\x69'
 a.add(due+now14());a.jump(0x43,q)
 a.add(due);num14(a,'shop_due45');a.jump(0x3c,q)
 save14(a,'shop_due45',due);a.mark(q)
 # Per-row refresh can be earlier than the shop-wide refresh.
 it=loop16(a,G17+op(0x6f,0x06005f34),LSHOP17,q+'_rows',q+'_end')
 a.add(it);a.jump(0x39,q+'_rows_next');itemdue=it+op(0x6f,0x06002a19)+b'\x69'
 a.add(itemdue+now14());a.jump(0x43,q+'_rows_next')
 a.add(itemdue);num14(a,'shop_due45');a.jump(0x3c,q+'_rows_next')
 save14(a,'shop_due45',itemdue);a.mark(q+'_rows_next');next16(a,q+'_rows');a.mark(q+'_end')
 num14(a,'waiting30_'+feature);a.jump(0x39,q+'_scanned')
 wait30(a,feature,60);a.jump(0x38,q+'_done');a.mark(q+'_scanned')
 save14(a,'done30_'+feature,read17('shop_due45'));save14(a,'retry30_'+feature,b'\x16')
 shop_log45(a,'shop_scan45');release30(a,feature);a.mark(q+'_done')
