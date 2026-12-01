from pathlib import Path
p=Path('egskip/src/com/yuuki/egskip/RootOps.java');s=p.read_text().replace('32768,65536}', '32768,65536,131072}').replace('~73216','~204288').replace('EGSKIP_WATCH_V09','EGSKIP_WATCH_V10').replace('q(FLAGS+"/feature65536")+"; touch "','q(FLAGS+"/feature65536")+" "+q(FLAGS+"/feature131072")+"; touch "')
line='  for(int bit:new int[]{1,2,4,8,16,32,64,128,256,512,1024,2048,4096,8192,16384,32768,65536,131072})s.append((mask&bit)'
epoch='  if((mask&131072)!=0)s.append("if [ ! -f "+q(FLAGS+"/feature131072")+" ]; then if [ -f "+q(FLAGS+"/feature131073")+" ]; then rm -f "+q(FLAGS+"/feature131073")+" || exit 4; else touch "+q(FLAGS+"/feature131073")+" || exit 4; fi; fi\\n");\n'
s=s.replace(line,epoch+line)
needle=' static void consumeStopped(Context c)'
method=''' static Result setReserve(Context c,int count)throws Exception{
  if(count<0||count>30)return new Result(false,"保留次数必须为 0～30");
  String lock=FLAGS+"/reserve-updating";StringBuilder b=new StringBuilder("mkdir -p "+q(FLAGS)+" || exit 3\\n");
  b.append("touch "+q(lock)+" || exit 4\\ntrap ").append(q("rm -f "+q(lock))).append(" EXIT\\n");
  for(int n=0;n<=30;n++)b.append("rm -f "+q(FLAGS+"/reserve"+n)+" || exit 4\\n");
  b.append("touch "+q(FLAGS+"/reserve"+count)+" || exit 4\\necho '派遣保留次数已更新'\\n");return shell(c,b.toString());
 }
'''
s=s.replace(needle,method+needle);p.write_text(s)
p=Path('egskip/src/com/yuuki/egskip/OverlayService.java');s=p.read_text().replace('private int category=2;','private int category=2;private int reserve=3;').replace('"竞技场自动确认布阵"};','"竞技场自动确认布阵","自动派遣 · 保留次数暂停"};').replace('"选定对手后使用当前阵容确认"};','"选定对手后使用当前阵容确认","仅卷轴任务；>10次可耗钻加速，≤10次只派遣"};').replace('{8,10,13,12}', '{8,10,13,12,17}').replace('new Switch[17]','new Switch[18]').replace('i<17','i<18')
s=s.replace('RootOps.consumeStopped(this);mask=', 'RootOps.consumeStopped(this);reserve=getSharedPreferences("floating",0).getInt("reserve",3);mask=')
s=s.replace('0xffffc084,12);TextView paid=', '0xffffc084,12,17);reserveControls(list);TextView paid=')
s=s.replace('只检查未派遣任务；刷到召唤卷轴就停止。关闭再开启可重刷。','仅刷卷轴：命中停止。配合自动派遣可连续执行，到保留次数即暂停。')
needle=' void draw(){'
method=''' void reserveControls(LinearLayout list){
  gap(list,9);LinearLayout row=new LinearLayout(this);row.setGravity(Gravity.CENTER_VERTICAL);row.setPadding(dp(8),dp(6),dp(8),dp(6));row.setBackground(bg(0xff253543,10));TextView title=text("剩余几次暂停",12,INK);row.addView(title,new LinearLayout.LayoutParams(0,-2,1));
  Button minus=new Button(this);minus.setText("−");minus.setTextSize(18);minus.setTextColor(ACCENT);minus.setBackground(bg(0xff314759,8));row.addView(minus,new LinearLayout.LayoutParams(dp(34),dp(36)));
  TextView value=text(String.valueOf(reserve),15,INK);value.setGravity(Gravity.CENTER);row.addView(value,new LinearLayout.LayoutParams(dp(36),dp(36)));
  Button plus=new Button(this);plus.setText("+");plus.setTextSize(18);plus.setTextColor(ACCENT);plus.setBackground(bg(0xff314759,8));row.addView(plus,new LinearLayout.LayoutParams(dp(34),dp(36)));list.addView(row);
  minus.setOnClickListener(v->changeReserve(Math.max(0,reserve-1),value));plus.setOnClickListener(v->changeReserve(Math.min(30,reserve+1),value));
 }
 void changeReserve(final int next,final TextView value){if(busy||next==reserve)return;busy=true;if(state!=null)state.setText("正在更新保留次数…");MainActivity.WORK.execute(()->{RootOps.Result r;try{r=RootOps.setReserve(this,next);}catch(Exception e){r=new RootOps.Result(false,e.toString());}final RootOps.Result result=r;ui.post(()->{busy=false;if(result.ok){reserve=next;getSharedPreferences("floating",0).edit().putInt("reserve",reserve).apply();value.setText(String.valueOf(reserve));}if(state!=null)state.setText(result.ok?"剩余 "+reserve+" 次或更少时暂停":"设置失败，请检查 Root 授权");});});}
'''
s=s.replace(needle,method+needle);p.write_text(s)
p=Path('egskip/src/com/yuuki/egskip/MainActivity.java');s=p.read_text().replace('new Switch[17]','new Switch[18]').replace('i<17','i<18').replace('自动操作 0.9','自动操作 0.10')
s=s.replace('RootOps.consumeStopped(this);boolean migrated=', 'RootOps.consumeStopped(this);if(getSharedPreferences("floating",0).getInt("prepared_code",0)!=10)getSharedPreferences("floating",0).edit().putBoolean("prepared",false).apply();boolean migrated=')
s=s.replace('if(r.ok)r=RootOps.setMask(this,selected);','if(r.ok)r=RootOps.setReserve(this,getSharedPreferences("floating",0).getInt("reserve",3));if(r.ok)r=RootOps.setMask(this,selected);')
s=s.replace('.putBoolean("prepared",true).apply();startPanel()', '.putBoolean("prepared",true).putInt("prepared_code",10).apply();startPanel()')
p.write_text(s)
p=Path('egskip/AndroidManifest.xml');p.write_text(p.read_text().replace('versionCode="9"','versionCode="10"').replace('0.9-refined-test','0.10-dispatch-policy-test'))
p=Path('egskip/build.sh');p.write_text(p.read_text().replace('v09classes','v10classes').replace('unsigned-v09','unsigned-v10').replace('aligned-v09','aligned-v10').replace('PixelAnimationHelper_0.9_refined_test.apk','PixelAnimationHelper_0.10_dispatch_policy_test.apk'))
