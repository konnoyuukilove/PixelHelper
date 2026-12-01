package com.yuuki.egskip;
import java.nio.file.*;
public class Recovery105Test {
 static int checks;
 static void ok(boolean b,String s){checks++;if(!b)throw new AssertionError(s);}
 static MinePlanner.MapData read(Path d,String n)throws Exception{return MinePlanner.parse(new String(Files.readAllBytes(d.resolve(n)),"UTF-8"));}
 static MinePlanner.MapData copy(MinePlanner.MapData m){return MinePlanner.parse(MineReplay.snapshot(m));}
 static MinePlanner.Cell cell(MinePlanner.MapData m,int id){for(MinePlanner.Cell c:m.cells)if(c.id==id)return c;throw new AssertionError("missing grid"+id);}
 static MinePlanner.Plan plan(MineReplay d,MinePlanner.MapData m,MinePlanner.MapData origin){d.reset();return MineRoute56.chooseRecorded70(d,m,origin,origin);}
 public static void main(String[] args)throws Exception {
  Path r=Paths.get(args[0]);MineReplay db=MineReplay.read(r.resolve("fixtures104/player-record.txt").toFile());
  MinePlanner.MapData m=read(r.resolve("fixtures105"),"current.txt"),full=read(r.resolve("fixtures105"),"full.txt");String encoded=db.encode();
  MinePlanner.Plan p=plan(db,m,full);System.out.println("Actual depth192608: "+p.note+" grid="+p.id+" index="+p.index+" tool="+p.tool);
  ok(p.id==1155640&&p.index==627&&p.tool==1028&&!p.alert,"actual resource-bearing extra dig resumes original recorded drill");
  ok(encoded.equals(db.encode()),"saved demonstrations unchanged");
  MinePlanner.MapData corrupt=copy(full);cell(corrupt,1155639).res=999;
  ok(plan(db,m,corrupt).index<0,"resource depletion without matching original identity cannot authorize a tool");
  MinePlanner.MapData missing=copy(full);missing.cells.remove(cell(missing,1155639));
  ok(plan(db,m,missing).id==1155640,"complete intact template can recover a missing earlier cell");
  MinePlanner.MapData incomplete=copy(full);cell(incomplete,1155639).ground=0;cell(incomplete,1155639).res=0;
  ok(plan(db,m,incomplete).id==1155640,"complete intact template survives a reconnect with already-cleared exports");
  for(int[] change:new int[][]{{1155640,2,0},{1155640,1,7},{1155613,1,8},{1155620,2,99},{1155639,0,999}}){
   MinePlanner.MapData x=copy(m);cell(x,change[0]).ground=change[1];cell(x,change[0]).res=change[2];
   ok(plan(db,x,full).index<0,"changed target/intact terrain/resources cannot gain a guessed drill: "+change[0]);
  }
  MinePlanner.MapData x=copy(m);cell(x,1155613).res=9003;ok(plan(db,x,full).alert&&plan(db,x,full).note.contains("金蛋"),"live gold still stops all tools");
  x=copy(m);x.lineTools=0;x.fallbackPicks=false;ok(plan(db,x,full).index<0,"missing drill inventory still stops");
  x=copy(m);x.allowTools=false;x.fallbackPicks=false;ok(plan(db,x,full).index<0,"tool opt-out still stops");
  for(String group:db.groups.keySet()){db.replayGroup=group;db.revision++;p=plan(db,m,full);ok(group.equals("1794741975633")?p.id==1155640:p.index<0,"explicit group respected: "+group);}db.replayGroup="";db.revision++;
  // Several separately certified digs are progress; unknown resource destruction is not.
  x=copy(m);cell(x,1155620).ground=0;cell(x,1155620).res=0;cell(x,1155622).ground=0;cell(x,1155622).res=0;
  ok(plan(db,x,full).id==1155640,"multiple certified completed cells do not force re-recording");
  // Partial two-hit stone progress is also evidence-bound and must retain resources.
  x=copy(m);cell(x,1155620).ground=1;
  ok(plan(db,x,full).id==1155640,"certified partial hard-stone hit is forward progress");
  db.reset();p=MineRoute56.chooseRecorded70(db,m,full,full);ok(p.id==1155640,"initial recorded drill");db.issued(copy(m));
  for(int n=0;n<20;n++){x=copy(m);x.nonce="1796115900:"+n;ok(MineRoute56.chooseRecorded70(db,x,full,full).index<0,"ACK barrier prevents repeated drill");}
  System.out.println("Recovery105 PASS: "+checks+" checks; user's actual192608 state; original627/1155640/drill; origin identity, target/resource, group, inventory, gold and ACK barriers.");
 }
}
