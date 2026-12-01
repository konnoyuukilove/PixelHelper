# Independent fast reroll: a single owned request, matching hero reply and
# attribute evaluation before any subsequent request. Never changes locks.
REFINE49_RVAS={0x98073,0x6b0e8,0x9d2c0,0x9d474,0x9cd5c}
for rv in REFINE49_RVAS:
 if not any(m[0]==rv for m in methods):methods.append((rv,0,code(rv),0))
REF49_DATA=b'\x02'+op(0x7b,0x40041e8)
def refine_alert49(a,key):
 q='refine_alert49_'+str(len(a.code));eq14(a,'refine_alertkey49',key,q);set14(a,'refine_alertkey49',key)
 ore_file49(a,'refine_alert_path49',join28(str28(now14(),'Int32'),s14('ore_colon49'),s14(key),s14('ore_colon49'),str28(read17('refine_seq71'),'Int32')))
 a.mark(q)
def refine_tick49():
 a=IL();q='rf49';data=REF49_DATA
 num14(a,'refine_wait49');a.jump(0x39,q+'_idle')
 num14(a,'refine_ack49');a.jump(0x3a,q+'_ack')
 elapsed14(a,'refine_sent49',15,q+'_done');save14(a,'refine_wait49',b'\x16');save14(a,'refine_halt49',b'\x17');refine_alert49(a,'refine_timeout49');serial_finish_family47(a,'refine_work49');a.jump(0x38,q+'_done')
 a.mark(q+'_ack');save14(a,'refine_wait49',b'\x16');save14(a,'refine_ack49',b'\x16')
 a.mark(q+'_idle');exists(a,4194304);a.jump(0x3a,q+'_enabled');save14(a,'refine_halt49',b'\x16');save14(a,'refine_force71',b'\x16');serial_finish_family47(a,'refine_work49');a.jump(0x38,q+'_done');a.mark(q+'_enabled')
 epoch=op(0x72,paths[4194305])+op(0x28,0x0a0000e1)+op(0x8c,0x0100014a)+op(0x6f,0x0a0000ec)
 a.add(epoch);get14(a,'refine_epoch49');a.add(op(0x28,0x0a000085));a.jump(0x3a,q+'_epoch');ore_text49(a,'refine_epoch49',epoch);save14(a,'refine_halt49',b'\x16');set14(a,'refine_alertkey49','empty');a.mark(q+'_epoch')
 
 # UI/identity guards keep this tied to the currently visible blessing page.
 a.add(op(0x28,0x06004edd)+b'\x02');a.jump(0x40,q+'_release')
 a.add(data);a.jump(0x39,q+'_release');a.add(b'\x02'+op(0x7b,0x40041ed));a.jump(0x39,q+'_release')
 btn=b'\x02'+op(0x72,0x700107a8)+b'\x16\x14'+op(0x6f,0x0a00046d)
 a.add(btn);a.jump(0x39,q+'_release');a.add(btn+op(0x6f,0x0a000118));a.jump(0x39,q+'_release')
 a.add(b'\x02'+op(0x7b,0x40041ec));a.jump(0x3a,q+'_done')
 serial_allowed47(a,'refine_work49',q+'_done')
 for key in ['pending','dispatch32_pending','park27_pending']:
  get14(a,key);a.add(op(0x28,0x0a000290));a.jump(0x39,q+'_done')
 hero_guard=b'\x02'+op(0x7b,0x40041f2);a.add(hero_guard);a.jump(0x39,q+'_release');a.add(data+op(0x6f,0x0600629c)+hero_guard+op(0x6f,0x06000542));a.jump(0x40,q+'_release')
 a.add(data+b'\x16'+op(0x6f,0x06006299))
 dic=data+op(0x6f,0x060062a8);a.add(dic);a.jump(0x39,q+'_release')
 # Export the game's complete localized attribute catalog once per process.
 get14(a,'refine_catalog71');a.add(op(0x28,0x0a000290));a.jump(0x39,q+'_catalog_done71')
 catalog=op(0x28,RF71_CONFIG)+op(0x6f,0x0a0004aa)+op(0x28,RF71_CAST)+op(0x28,RF71_ARRAY)
 save14(a,'refine_catalog_ix71',b'\x16');set14(a,'refine_catalog71','empty')
 a.mark(q+'_catalog_loop71');num14(a,'refine_catalog_ix71');a.add(catalog+b'\x8e\x69');a.jump(0x3c,q+'_catalog_done71')
 item=catalog+read17('refine_catalog_ix71')+b'\x9a'+op(0x74,type18('HeroAttributeTypeConfig'))
 a.add(item);a.jump(0x39,q+'_catalog_next71')
 name=item+op(0x7b,0x0400007c)+op(0x28,0x2b000001)+op(0x28,0x06004ded)
 ore_text49(a,'refine_catalog71',join28(s14('refine_catalog71')+op(0x28,0x06004ec0),s14('refine_catalog_tag71'),str28(item+op(0x7b,0x0400007b),'Int32'),s14('ore_comma49'),name,s14('newline')))
 a.mark(q+'_catalog_next71');inc14(a,'refine_catalog_ix71');a.jump(0x38,q+'_catalog_loop71');a.mark(q+'_catalog_done71')
 set14(a,'refine_keep71','refine_default71');a.add(s14('refine_keep_path71')+op(0x28,0x0a0000e1));a.jump(0x39,q+'_keep_ready71')
 ore_text49(a,'refine_keep71',s14('refine_keep_path71')+op(0x28,0x0a0000d9));a.mark(q+'_keep_ready71')
 get14(a,'refine_keep71');get14(a,'refine_oldkeep71');a.add(op(0x28,0x0a000085));a.jump(0x3a,q+'_keep_same71')
 ore_text49(a,'refine_oldkeep71',s14('refine_keep71')+op(0x28,0x06004ec0));save14(a,'refine_halt49',b'\x16');set14(a,'refine_alertkey49','empty');ore_file49(a,'refine_alert_path49',s14('empty'));a.mark(q+'_keep_same71')
 # Explicit pause mode and counts. Defaults restore the user's 3-SS rule.
 set14(a,'refine_rules76','refine_rules_default76');a.add(s14('refine_rules_path76')+op(0x28,0x0a0000e1));a.jump(0x39,q+'_rules_ready76')
 ore_text49(a,'refine_rules76',s14('refine_rules_path76')+op(0x28,0x0a0000d9));a.mark(q+'_rules_ready76')
 rule=s14('refine_rules76')+op(0x28,0x06004ec0)+i16(10)+b'\x17'+op(0x6f,0x0a000182)
 a.add(rule+b'\x8e\x69'+i16(4));a.jump(0x40,q+'_rules_bad76')
 for ri,rkey,limit in [(0,'refine_mode76',2),(1,'refine_need_ss76',5),(2,'refine_need_sss76',5),(3,'refine_include_locked76',1)]:
  save14(a,rkey,rule+i16(ri)+b'\x9a'+op(0x28,0x0a00017f));num14(a,rkey);a.add(b'\x16');a.jump(0x3f,q+'_rules_bad76');num14(a,rkey);a.add(i16(limit));a.jump(0x3d,q+'_rules_bad76')
 num14(a,'refine_mode76');a.jump(0x3a,q+'_rules_valid76');num14(a,'refine_need_ss76');num14(a,'refine_need_sss76');a.add(b'\x60');a.jump(0x39,q+'_rules_bad76');a.mark(q+'_rules_valid76')
 get14(a,'refine_rules76');get14(a,'refine_oldrules76');a.add(op(0x28,0x0a000085));a.jump(0x3a,q+'_rules_same76')
 ore_text49(a,'refine_oldrules76',s14('refine_rules76')+op(0x28,0x06004ec0));save14(a,'refine_halt49',b'\x16');set14(a,'refine_alertkey49','empty');ore_file49(a,'refine_alert_path49',s14('empty'));a.mark(q+'_rules_same76')
 # Read actual quality codes from the user's own visible attributes; no assumed ordinal table.
 ore_text49(a,'refine_values49',join28(str28(hero_guard+op(0x6f,0x06000542)),s14('newline')))
 for ix in range(1,6):
  nxt=q+'_export'+str(ix);a.add(dic+i16(ix)+op(0x6f,0x0a00136c));a.jump(0x39,nxt)
  row=dic+i16(ix)+op(0x6f,0x0a000dec)
  ore_text49(a,'refine_values49',join28(s14('refine_values49')+op(0x28,0x06004ec0),str28(i16(ix),'Int32'),s14('ore_comma49'),str28(row+op(0x6f,0x060034bf)),s14('newline')));a.mark(nxt)
 # Publish unchanged calibration data at most once/second; changed results
 # publish immediately. Quality evaluation and requests below are not delayed.
 ore_text49(a,'refine_export73',join28(s14('refine_values49')+op(0x28,0x06004ec0),s14('refine_catalog71')+op(0x28,0x06004ec0),s14('ore_end49')))
 get14(a,'refine_export73');get14(a,'refine_export_last73');a.add(op(0x28,0x0a000085));a.jump(0x39,q+'_publish73')
 elapsed14(a,'refine_export_at73',1,q+'_published73');a.mark(q+'_publish73')
 ore_file49(a,'refine_values_path49',s14('refine_export73')+op(0x28,0x06004ec0));ore_text49(a,'refine_export_last73',s14('refine_export73')+op(0x28,0x06004ec0));save14(a,'refine_export_at73',now14());a.mark(q+'_published73')
 a.add(s14('refine_grade_path49')+op(0x28,0x0a0000e1));a.jump(0x39,q+'_calibrate')
 ore_text49(a,'refine_config49',s14('refine_grade_path49')+op(0x28,0x0a0000d9))
 cfg=s14('refine_config49')+op(0x28,0x06004ec0)+i16(10)+b'\x17'+op(0x6f,0x0a000182)
 a.add(cfg+b'\x8e\x69\x18');a.jump(0x40,q+'_calibrate')
 save14(a,'refine_ss49',cfg+b'\x16\x9a'+op(0x28,0x0a00017f));save14(a,'refine_rank49',cfg+b'\x17\x9a'+op(0x28,0x0a00017f))
 num14(a,'refine_ss49');a.add(b'\x16');a.jump(0x3e,q+'_calibrate');num14(a,'refine_rank49');num14(a,'refine_ss49');a.jump(0x3e,q+'_calibrate')
 save14(a,'refine_sss_count76',b'\x16');save14(a,'refine_count49',b'\x16');save14(a,'refine_new49',b'\x16');save14(a,'refine_locked49',b'\x16')
 # Five indexed attributes, including existing locked SS for the 3-SS rule.
 for index in range(1,6):
  nxt=q+'_slot'+str(index);a.add(dic+i16(index)+op(0x6f,0x0a00136c));a.jump(0x39,nxt)
  it=dic+i16(index)+op(0x6f,0x0a000dec);a.add(it);a.jump(0x39,nxt)
  
  num14(a,'refine_include_locked76');a.jump(0x3a,nxt+'_count76');a.add(it+op(0x6f,0x060034c3));a.jump(0x3a,nxt+'_counted76');a.mark(nxt+'_count76')
  a.add(it+op(0x6f,0x060034bf));num14(a,'refine_ss49');a.jump(0x44,nxt+'_counted76');inc14(a,'refine_count49')
  a.add(it+op(0x6f,0x060034bf));num14(a,'refine_rank49');a.jump(0x44,nxt+'_counted76');inc14(a,'refine_sss_count76');a.mark(nxt+'_counted76')
  a.add(it+op(0x6f,0x060034c3));a.jump(0x39,nxt+'_unlocked');inc14(a,'refine_locked49');a.jump(0x38,nxt)
  a.mark(nxt+'_unlocked')
  attrs=it+op(0x6f,0x060034bd);a.add(attrs);a.jump(0x39,nxt);a.add(attrs+op(0x6f,gl16(0x060034bd)[0]));a.jump(0x39,nxt)
  ident=attrs+b'\x16'+op(0x6f,0x0a0004c7)+op(0x6f,0x0600052f)
  config=ident+op(0x8c,0x01000183)+op(0x28,0x2b000100)
  a.add(config);a.jump(0x39,nxt)
  text=config+op(0x7b,0x0400007c)+op(0x28,0x2b000001)+op(0x28,0x06004ded)
  get14(a,'refine_keep71');a.add(join28(s14('newline'),text,s14('newline'))+op(0x6f,0x0a00026a));a.jump(0x39,nxt)
  a.add(it+op(0x6f,0x060034bf));num14(a,'refine_ss49');a.jump(0x44,nxt);save14(a,'refine_new49',b'\x17');a.mark(nxt)
 num14(a,'refine_halt49');a.jump(0x3a,q+'_release')
 num14(a,'refine_force71');a.jump(0x3a,q+'_manual71')
 num14(a,'refine_mode76');a.add(b'\x17');a.jump(0x3b,q+'_attribute76')
 for required,count in [('refine_need_ss76','refine_count49'),('refine_need_sss76','refine_sss_count76')]:
  skip=q+'_no_'+required;num14(a,required);a.jump(0x39,skip);num14(a,count);num14(a,required);a.jump(0x3c,q+'_count_hit76');a.mark(skip)
 num14(a,'refine_mode76');a.jump(0x39,q+'_manual71');a.mark(q+'_attribute76');num14(a,'refine_new49');a.jump(0x3a,q+'_hit');a.mark(q+'_manual71')
 num14(a,'refine_locked49');a.add(b'\x1b');a.jump(0x3c,q+'_empty')
 # Match native per-lock material costs, never purchase missing materials.
 for getter in [0x060062ae,0x060062b0]:
  lst=data+op(0x6f,getter);refs=gl16(getter);a.add(lst);a.jump(0x39,q+'_empty');a.add(lst+op(0x6f,refs[0]));num14(a,'refine_locked49');a.jump(0x3e,q+'_empty')
  item=lst+read17('refine_locked49')+op(0x6f,refs[1]);a.add(item);a.jump(0x39,q+'_empty');a.add(item+op(0x6f,0x060003eb)+op(0x28,0x06004e35)+item+op(0x6f,0x060003ed)+b'\x6e');a.jump(0x44,q+'_empty')
 save14(a,'refine_force71',b'\x16');inc14(a,'refine_seq71');set14(a,'refine_alertkey49','empty');ore_file49(a,'refine_alert_path49',s14('empty'))
 hero=b'\x02'+op(0x7b,0x40041f2);a.add(hero);a.jump(0x39,q+'_release');save14(a,'refine_hero49',hero+op(0x6f,0x06000542))
 set14(a,'serial_family47','refine_work49');save14(a,'serial_lane47',b'\x15');save14(a,'serial_started47',now14());save14(a,'refine_wait49',b'\x17');save14(a,'refine_ack49',b'\x16');save14(a,'refine_sent49',now14())
 a.add(b'\x02\x17'+op(0x7d,0x40041ec));a.add(msg16(0x060034d3,(0x060034d2,read17('refine_hero49'))));a.jump(0x38,q+'_done')
 a.mark(q+'_count_hit76');save14(a,'refine_halt49',b'\x17');refine_alert49(a,'refine_count_hit76');a.jump(0x38,q+'_release')
 a.mark(q+'_rules_bad76');refine_alert49(a,'refine_rule_bad76');a.jump(0x38,q+'_release')
 a.mark(q+'_hit');save14(a,'refine_halt49',b'\x17');refine_alert49(a,'refine_hit49');a.jump(0x38,q+'_release')
 a.mark(q+'_calibrate');refine_alert49(a,'refine_calibrate49');a.jump(0x38,q+'_release')
 a.mark(q+'_empty');save14(a,'refine_halt49',b'\x17');refine_alert49(a,'refine_empty49')
 a.mark(q+'_release');serial_finish_family47(a,'refine_work49');a.mark(q+'_done');return a.finish()
def refine_before49(rv):
 if rv==0x98073:return refine_tick49()
 if rv==0x6b0e8:
  a=IL();num14(a,'refine_wait49');a.jump(0x39,'done');a.add(b'\x04'+op(0x6f,0x060034d4));num14(a,'refine_hero49');a.jump(0x40,'done');save14(a,'refine_ack49',b'\x17');a.mark('done');return a.finish()
 if rv==0x9d2c0:
  a=IL();exists(a,4194304);a.jump(0x39,'done')
  a.add(REF49_DATA+b'\x16'+op(0x6f,0x06006299));a.add(b'\x02\x16'+op(0x7d,0x40041ec)+b'\x02'+op(0x28,0x06006595))
  a.add(i16(25)+b'\x6a\x02\xfe\x06'+struct.pack('<I',0x06006594)+op(0x73,0x0a0000ab)+op(0x28,0x06004eef)+b'\x26\x2a');a.mark('done');return a.finish()
 if rv==0x9cd5c:
  a=IL();exists(a,4194304);a.jump(0x39,'done')
  # A manual press is one explicit roll. Never overlap an owned/in-flight roll.
  num14(a,'refine_wait49');a.jump(0x3a,'return');a.add(b'\x02'+op(0x7b,0x40041ec));a.jump(0x3a,'return')
  save14(a,'refine_halt49',b'\x16');save14(a,'refine_force71',b'\x17');set14(a,'refine_alertkey49','empty');ore_file49(a,'refine_alert_path49',s14('empty'))
  a.add(b'\x02'+op(0x28,0x06006594));a.mark('return');a.add(b'\x2a');a.mark('done');return a.finish()
 if rv==0x9d474:
  a=IL();exists(a,4194304);a.jump(0x39,'done');a.add(b'\x2a');a.mark('done');return a.finish()
 return b''
