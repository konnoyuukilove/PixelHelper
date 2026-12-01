package com.yuuki.egskip;
public class Backtrack65Test {
 static void ok(boolean b,String why){if(!b)throw new AssertionError(why);}
 static MinePlanner.MapData copy(MinePlanner.MapData m){return MinePlanner.parse(MineReplay.snapshot(m));}
 static MinePlanner.MapData map(int above,int ground,int resource){
  MinePlanner.MapData m=new MinePlanner.MapData();m.nonce="2000000000:1";m.depth=185906;m.snap=6;m.base=185900;m.picks=80;m.areaTools=20;m.lineTools=20;
  for(int i=0;i<108;i++){MinePlanner.Cell c=new MinePlanner.Cell();c.id=185900*6+i+1;c.index=i;c.ground=1;c.res=0;c.unlocked=1;m.cells.add(c);}
  MinePlanner.Cell upper=m.cells.get((6-above)*6+3);upper.ground=ground;upper.res=resource;return m;
 }
 static MineReplay.Step step(MinePlanner.MapData m,int index,int tool,int order){MineReplay.Step s=new MineReplay.Step();s.id="65000:"+order;s.group="65000";s.name=order==1?"回头拿上面的资源":"再向下挖";s.before=copy(m);s.before.nonce=(2000000000L+order)+":1";s.tool=tool;s.rel=index-m.snap*6;return s;}
 static void scenario(int above,int ground,int res,int tool){
  MinePlanner.MapData m=map(above,ground,res);int top=(6-above)*6+3,bottom=6*6+2;MineReplay db=new MineReplay();db.add(step(m,top,tool,1));MinePlanner.MapData after=copy(m);after.cells.get(top).ground=0;after.cells.get(top).res=0;after.nonce="2000000003:1";db.add(step(after,bottom,1026,2));
  MinePlanner.Plan p=MineRoute56.choose(db,m,m);ok(p.index==top&&p.tool==tool,"must replay upper action before descending: above="+above+" res="+res+" actual="+p.index+" "+p.note);
  db.issued(m);p=MineRoute56.choose(db,m,m);ok(p.index<0&&!p.alert,"same in-flight nonce waits without duplicate spend");
  p=MineRoute56.choose(db,after,after);ok(p.index==bottom&&p.tool==1026,"only after upper item is collected continue recorded descent");
  p=MineRoute56.choose(db,after,after);ok(p.index==bottom,"collected upper target is never mined again");
 }
 public static void main(String[] args){
  for(int above:new int[]{2,3,4,5,6}){scenario(above,1,1,1026);scenario(above,1,22,1026);scenario(above,0,1,0);}
  scenario(4,1,0,1029);scenario(4,1,0,1028);
  MinePlanner.MapData m=map(4,1,1);MineReplay db=new MineReplay();db.add(step(m,15,1026,1));m.picks=0;ok(MineRoute56.choose(db,m,m).alert,"no picks still pauses rather than spend tools");
  System.out.println("Backtrack65: screenshot-shaped 185906 fixture; upper pick/item/free pickup 2-6 rows above replayed before descent, recorded bomb/drill retained, ACK wait and already-collected skips, empty-pick protection passed");
 }
}
