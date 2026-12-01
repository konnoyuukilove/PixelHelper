def trace_work52(a):
 ore_file49(a,'trace_work_path52',join28(str28(now14(),'Int32'),s14('diag28_sep'),s14('last_action')+op(0x28,0x06004ec0)))
def trace_ui52(rv):
 a=IL();exists(a,262144);exists(a,2097152);a.add(b'\x60');a.jump(0x39,'done');a.add(s14('trace_enabled52')+op(0x28,0x0a0000e1));a.jump(0x39,'done')
 # Bound callback sampling across ALL alternating callbacks, not per name.
 save14(a,'last_ui52',i16(rv));elapsed14(a,'last_ui_at52',1,'done')
 save14(a,'last_ui52',i16(rv));save14(a,'last_ui_at52',now14());ore_file49(a,'trace_ui_path52',join28(str28(now14(),'Int32'),s14('diag28_sep'),s14('trace52_'+str(rv))))
 a.mark('done');return a.finish()
