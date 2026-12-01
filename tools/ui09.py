from pathlib import Path
p=Path('egskip/src/com/yuuki/egskip/OverlayService.java');s=p.read_text().replace('private int mask;','private int mask;private int category=2;')
s=s.replace('"普通战斗快进"','""').replace('"已有结果后结束普通回放"','""')
s=s.replace('"竞技场回放与结果"};','"竞技场回放与结果","挖矿喂宠物加速","竞技场自动确认布阵"};')
s=s.replace('"消耗钻石刷新；命中后停止"','"结果返回即续刷；耗钻，命中停止"').replace('"由你选对手、布阵并确认"};','"只跳回放与结算，不自动选择对手","加快喂食动作与日志，保留亲密度结算","选定对手后使用当前阵容确认"};')
s=s.replace(' public IBinder', ' static final String[] CATEGORIES={"英灵","冒险","战斗","宝箱","城镇"};\n static final int[][] GROUPS={ {},{6,1,11,14,16},{4,2,5,15,3},{7,9},{8,10,13,12} };\n public IBinder',1)
s=s.replace('getInt("mask",0);','getInt("mask",0)&~1;')
s=s.replace('options=new Switch[15]','options=new Switch[17]')
start=s.index('   section(list,"主线与战斗"');end=s.index('   gap(panel,8);state=',start)
s=s[:start]+'''   switch(category){
    case 0: TextView empty=text("英灵页面暂无独立功能",13,MUTED);empty.setPadding(dp(10),dp(26),dp(10),dp(18));list.addView(empty);break;
    case 1:section(list,"无尽挑战","爬塔",0xffb5abff,6,1,11);section(list,"远古战场","竞技场",0xfff2a4b6,14,16);break;
    case 2:section(list,"主线挑战","回放 / 重试",0xff77d6f3,4,2,5);section(list,"挖矿","宠物互动",0xffffd187,15);section(list,"奖励提示","通用展示",ACCENT,3);break;
    case 3:section(list,"宝箱","当前类型 / 当前数量",0xffffd187,7,9);break;
    case 4:section(list,"召唤","英灵",0xffd5a6ee,8,10);section(list,"幻灵","召唤展示",0xff9edcb4,13);section(list,"派遣","快速刷新 · 耗钻",0xffffc084,12);TextView paid=text("只检查未派遣任务；刷到召唤卷轴就停止。关闭再开启可重刷。",10,0xffd5b28c);paid.setPadding(dp(4),dp(7),dp(4),dp(2));list.addView(paid);break;
   }gap(list,8);
'''+s[end:]
# Place the 5 category tabs above the scroll viewport, after the active status.
needle='   ScrollView scroll=new ScrollView(this);'
tabs='''   LinearLayout tabs=new LinearLayout(this);tabs.setPadding(0,dp(9),0,dp(5));for(int g=0;g<5;g++){final int selected=g;TextView tab=text(CATEGORIES[g],12,g==category?0xff132e31:MUTED);tab.setGravity(Gravity.CENTER);tab.setTypeface(null,Typeface.BOLD);tab.setBackground(bg(g==category?ACCENT:0xff202e3d,8));LinearLayout.LayoutParams tp=new LinearLayout.LayoutParams(0,dp(35),1);if(g>0)tp.leftMargin=dp(4);tabs.addView(tab,tp);tab.setOnClickListener(v->{category=selected;draw();});}panel.addView(tabs,new LinearLayout.LayoutParams(width,-2));
'''
s=s.replace(needle,tabs+needle)
s=s.replace('for(Switch s:options)s.setEnabled(false)','for(Switch s:options)if(s!=null)s.setEnabled(false)').replace('for(int i=0;i<15;i++){options[i].setChecked','for(int i=0;i<17;i++){if(options[i]==null)continue;options[i].setChecked')
p.write_text(s)
p=Path('egskip/src/com/yuuki/egskip/MainActivity.java');s=p.read_text().replace('new Switch[15]','new Switch[17]').replace('i<15','i<17').replace('if(opts[i].isChecked())','if(opts[i]!=null&&opts[i].isChecked())').replace('for(Switch s:opts)s.setChecked(false)','for(Switch s:opts)if(s!=null)s.setChecked(false)').replace('schema",0)<5','schema",0)<9').replace('putInt("schema",5)','putInt("schema",9)').replace('自动操作 0.8','自动操作 0.9')
a=s.index('  String[] names=');z=s.index('  state=text(',a)
s=s[:a]+'''  String[] names=OverlayService.NAMES,detail=OverlayService.NOTES;int m=getSharedPreferences("floating",0).getInt("mask",0)&~1;
  for(int g=0;g<5;g++){TextView heading=text(OverlayService.CATEGORIES[g],20,ACCENT);heading.setTypeface(null,Typeface.BOLD);p.addView(heading);gap(p,10);if(g==0){p.addView(text("此页暂无独立功能",12,0xffb1c1d3));gap(p,14);}for(int i:OverlayService.GROUPS[g]){LinearLayout card=new LinearLayout(this);card.setOrientation(1);card.setPadding(dp(14),dp(8),dp(14),dp(12));card.setBackground(bg(CARD));opts[i]=new Switch(this);opts[i].setText(names[i]);opts[i].setTextColor(FG);opts[i].setTextSize(16);opts[i].setChecked((m&(1<<i))!=0);card.addView(opts[i],new LinearLayout.LayoutParams(-1,dp(48)));card.addView(text(detail[i],12,0xffb1c1d3));p.addView(card);gap(p,10);}}
'''+s[z:]
p.write_text(s)
p=Path('egskip/src/com/yuuki/egskip/RootOps.java');s=p.read_text().replace('128,256,512,1024,2048,4096,8192,16384}', '128,256,512,1024,2048,4096,8192,16384,32768,65536}').replace('static Result setMask(Context c,int mask)throws Exception{','static Result setMask(Context c,int mask)throws Exception{\n  mask &= ~1;').replace('~7680','~73216').replace('q(FLAGS+"/feature4096")+"; touch "','q(FLAGS+"/feature4096")+" "+q(FLAGS+"/feature65536")+"; touch "').replace('EGSKIP_WATCH_V08','EGSKIP_WATCH_V09')
p.write_text(s)
p=Path('egskip/AndroidManifest.xml');s=p.read_text().replace('versionCode="8"','versionCode="9"').replace('0.8-dispatch-test','0.9-refined-test');p.write_text(s)
