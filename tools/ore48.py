# On the existing main-thread timer, mine only the currently displayed MineWindow.
# Serial ownership spans all single-cell operations until picks run out or the
# page closes. Planning and tool selection use the validated 0.46 mailbox.
ORE48_DATA=inst16('MineData');ORE48_LIST=gl16(0x06006140)
methods.append((0x65d34,0,code(0x65d34),0))
def ore_feedback62(a,label):
 # Refresh at most every five seconds for unchanged states. Never drive actions.
 q='ore_feedback62_'+str(len(a.code));eq14(a,'ore_feedback62',label,q+'_same');a.jump(0x38,q+'_write')
 a.mark(q+'_same');elapsed14(a,'ore_feedback_at62',5,q+'_done')
 a.mark(q+'_write');set14(a,'ore_feedback62',label);save14(a,'ore_feedback_at62',now14())
 ore_file49(a,'ore_feedback_path62',join28(str28(now14(),'Int32'),s14('newline'),s14(label)))
 a.mark(q+'_done')

def ore_status48(a,label):
 q='ore_status48_'+str(len(a.code));eq14(a,'ore_status48',label,q)
 set14(a,'ore_status48',label);details28(a,'ore_status48',s14(label),True);a.mark(q)
def ore_reply48():
 a=IL();num14(a,'ore_wait48');num14(a,'ore_halt48');a.add(b'\x60');a.jump(0x39,'done')
 a.add(b'\x04'+op(0x6f,0x06002c29));num14(a,'ore_grid48');a.jump(0x40,'done')
 a.add(b'\x04'+op(0x6f,0x06002c31));num14(a,'ore_index48');a.jump(0x40,'done')
 record_commit53(a);ore_receipt63(a,'receipt_ack63')
 save14(a,'ore_ack48',b'\x17');a.mark('done');return a.finish()
def ore_auto48(a):
 ore_publish_receipt63(a)
 q='ore48';top=op(0x28,0x06004edd)+op(0x75,type18('MineWindow'))
 # A matching late response is authoritative even after a timeout latch.
 num14(a,'ore_halt48');a.jump(0x39,q+'_late_done');num14(a,'ore_ack48');a.jump(0x39,q+'_late_done')
 save14(a,'ore_halt48',b'\x16');save14(a,'ore_wait48',b'\x16');save14(a,'ore_ack48',b'\x16');ore_text49(a,'ore_prev49',s14('empty'));ore_file49(a,'ore_alert_path55',s14('empty'));save14(a,'ore_next48',now14());a.mark(q+'_late_done')
 # Always drain an outstanding operation, even after opt-out or navigation.
 num14(a,'ore_wait48');a.jump(0x39,q+'_idle')
 num14(a,'ore_ack48');a.jump(0x3a,q+'_acked')
 ore_feedback62(a,'ore_wait62');elapsed14(a,'ore_sent48',15,'end')
 save14(a,'ore_wait48',b'\x16');save14(a,'ore_halt48',b'\x17');ore_status48(a,'ore_timeout48');ore_receipt63(a,'receipt_timeout63');ore_feedback62(a,'ore_timeout48');ore_file49(a,'ore_alert_path55',join28(str28(now14(),'Int32'),s14('ore_colon49'),s14('ore_timeout48')));serial_finish_family47(a,'ore_pick48');a.jump(0x38,'end')
 a.mark(q+'_acked');save14(a,'ore_wait48',b'\x16');save14(a,'ore_ack48',b'\x16');save14(a,'ore_halt48',b'\x16');save14(a,'ore_next48',now14());ore_file49(a,'ore_alert_path55',s14('empty'));ore_status48(a,'ore_reply48');serial_finish_family47(a,'ore_pick48')
 a.mark(q+'_idle');num14(a,'record_error53');a.jump(0x39,'record53_noerror');ore_file49(a,'ore_alert_path55',s14('record_error_text53'));a.mark('record53_noerror');exists(a,2097152);a.jump(0x3a,q+'_on');save14(a,'ore_halt48',b'\x16');serial_finish_family47(a,'ore_pick48');a.jump(0x38,q+'_done')
 a.mark(q+'_on')
 epoch=op(0x72,paths[2097153])+op(0x28,0x0a0000e1)+op(0x8c,0x0100014a)+op(0x6f,0x0a0000ec)
 a.add(epoch);get14(a,'ore_epoch48');a.add(op(0x28,0x0a000085));a.jump(0x3a,q+'_epoch_done');a.add(s14('ore_epoch48')+epoch+op(0x28,0x06004ec1));save14(a,'ore_halt48',b'\x16');ore_text49(a,'ore_prev49',s14('empty'));ore_file49(a,'ore_alert_path55',s14('empty'));a.mark(q+'_epoch_done')
 a.add(top);a.jump(0x3a,q+'_visible');serial_finish_family47(a,'ore_pick48');ore_feedback62(a,'ore_no_page62');a.jump(0x38,q+'_done');a.mark(q+'_visible')
 grid=ORE48_DATA+op(0x6f,0x06006140)
 # Observe after mine ACK drains, but before unrelated task ownership/UI guards.
 a.add(top+op(0x7b,0x400464d));a.jump(0x3a,q+'_view_ready62');ore_feedback62(a,'ore_init62');a.jump(0x38,q+'_done');a.mark(q+'_view_ready62')
 ore_observe62(a,top,grid,q)
 # MineWindow's own input mask/animation/ACK state is authoritative.
 # Main battle flags and historical request timestamps cannot disable this page.
 ore_farm_slot64(a)
 manor_yield54(a,q)
 serial_allowed47(a,'ore_pick48',q+'_busy62')
 for key in ['pending','dispatch32_pending','park27_pending']:
  get14(a,key);a.add(op(0x28,0x0a000290));a.jump(0x39,q+'_busy62')
 # _timerIdLock is a historical timer handle, never a lock-state boolean.
 # Native UnlockScreen hides Btn_listMask but leaves that handle nonzero.
 def blocked62(expr,branch,label):
  safe=q+'_pass62_'+str(len(a.code));a.add(expr);a.jump(branch,safe);ore_feedback62(a,label);a.jump(0x38,'end');a.mark(safe)
 blocked62(top+op(0x7b,0x4004662),0x39,'ore_animation62')
 mask62=top+s14('ore_mask_name62')+b'\x16\x14'+op(0x6f,0x0a00046d)
 blocked62(mask62,0x3a,'ore_init62')
 blocked62(mask62+op(0x6f,0x0a000309),0x39,'ore_mask62')
 blocked62(top+op(0x7b,0x400465a)+b'\x16',0x3f,'ore_touch62')
 a.add(now14());num14(a,'ore_next48');a.jump(0x3f,'end')
 ore_plan49(a,top,grid,q)
 a.mark(q+'_release');serial_finish_family47(a,'ore_pick48');a.jump(0x38,q+'_done');a.mark(q+'_busy62');ore_feedback62(a,'ore_daily62');a.mark(q+'_done')
