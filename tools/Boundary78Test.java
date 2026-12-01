package com.yuuki.egskip;
public class Boundary78Test {
 static int n;static void ok(boolean b,String why){n++;if(!b)throw new AssertionError(why);}
 static MinePlanner.MapData copy(MinePlanner.MapData m){return MinePlanner.parse(MineReplay.snapshot(m));}
 static MinePlanner.MapData map(){MinePlanner.MapData m=new MinePlanner.MapData();m.nonce="1000:1";m.depth=100;m.snap=1;m.picks=20;m.lineTools=2;m.areaTools=2;for(int i=0;i<42;i++){MinePlanner.Cell c=new MinePlanner.Cell();c.index=i;c.id=594+i+1;c.unlocked=1;c.ground=i<6?0:1;c.res=i<4?102:0;m.cells.add(c);}return m;}
 public static void main(String[] args)throws Exception{
  MineReplay db=new MineReplay();MinePlanner.MapData before=map();
  for(int i=0;i<4;i++){MineReplay.Step s=new MineReplay.Step();s.id="1000:"+(i+1);s.group="1000";s.name="reward"+i;s.tool=0;s.before=copy(before);s.rel=i-6;db.add(s);before.cells.get(i).res=0;}
  String saved=db.encode();
  for(int shift:new int[]{0,600,6000}){db.reset();MinePlanner.MapData m=map();m.depth+=shift/6;for(MinePlanner.Cell c:m.cells){c.id+=shift;if(c.index>=6){c.res=8888;c.ground=2;}}
   for(int i=0;i<4;i++){m.nonce="2000:"+i;MinePlanner.Plan p=MineRoute56.chooseRecorded70(db,m,m,m);ok(p.id==595+i+shift&&p.tool==0,"reward order before random map: "+p.note);db.issued(copy(m));ok(MineRoute56.chooseRecorded70(db,m,m,m).index<0,"wait ACK snapshot");m.cells.get(i).res=0;}
   m.nonce="2001:5";ok(MineRoute56.chooseRecorded70(db,m,m,m).index<0,"unknown new map pauses after rewards");
  }
  ok(saved.equals(db.encode()),"recording unchanged");db.reset();MinePlanner.MapData m=map();m.cells.get(4).res=9003;MinePlanner.Plan p=MineRoute56.chooseRecorded70(db,m,m,m);ok(p.alert&&p.index<0&&p.note.contains("金蛋"),"gold stops first");
  m=map();db.group("1000").enabled=false;db.revision++;ok(MineRoute56.chooseRecorded70(db,m,m,m).index<0,"disabled route ignored");
  System.out.println("Boundary78 PASS: "+n+" checks, four rewards, random next maps, translated depths, ACK, gold, recordings");
 }
}
