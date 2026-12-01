package com.yuuki.egskip;
import java.io.*;
public class MineReplayTest {
 static void ok(boolean b,String m){if(!b)throw new AssertionError(m);}
 static MinePlanner.MapData map(int snap,int shift,String nonce){MinePlanner.MapData m=new MinePlanner.MapData();m.snap=snap;m.nonce=nonce;m.picks=50;m.lineTools=40;m.areaTools=30;for(int i=-12;i<72;i++){int index=snap*6+i;if(index<0)continue;MinePlanner.Cell c=new MinePlanner.Cell();c.index=index;c.id=index+1+shift;c.ground=i%3==0?2:1;c.res=i==4?77:0;c.unlocked=1;m.cells.add(c);}return m;}
 static MineReplay.Step step(MinePlanner.MapData m,int tool,int rel){MineReplay.Step s=new MineReplay.Step();s.id="123:1";s.name="路线一 😺";s.before=m;s.tool=tool;s.rel=rel;return s;}
 public static void main(String[]args)throws Exception{
  MinePlanner.MapData a=map(10,0,"1:1"),b=map(100,600,"9:1");MineReplay db=new MineReplay();db.add(step(a,1026,4));MinePlanner.Plan p=db.choose(b);ok(p.index==604&&p.id==1205&&p.tool==1026,"translated target");
  db.issued(b);ok(db.choose(b).index<0,"same nonce waits");b.nonce="9:2";ok(db.choose(b).index<0&&!db.choose(b).alert&&!db.sentNonce.isEmpty(),"unchanged acknowledged map waits without double spending");db.reset();
  MinePlanner.MapData wrong=map(100,600,"9:3");MineReplay.target(wrong,5).res=999;ok(db.choose(wrong).alert,"unknown resource layout rejects");
  wrong=map(100,600,"9:4");MineReplay.target(wrong,4).unlocked=0;ok(db.choose(wrong).alert,"lock mismatch rejects");
  db.steps.get(0).tool=1028;wrong=map(100,600,"9:5");MineReplay.target(wrong,50).res=666;ok(db.choose(wrong).alert,"range tool checks hidden window");
  wrong=map(100,600,"9:6");wrong.allowTools=false;ok(db.choose(wrong).alert,"global no-tools honored");wrong.allowTools=true;wrong.lineTools=0;ok(db.choose(wrong).alert,"empty inventory halts");
  wrong.lineTools=2;ok(db.choose(wrong).tool==1028,"recorded tool preserved");db.steps.get(0).tool=1026;wrong.picks=0;ok(db.choose(wrong).alert,"no picks never changes tools");
  String encoded=db.encode();MineReplay copy=MineReplay.decode(encoded);ok(copy.steps.size()==1&&copy.steps.get(0).name.equals("路线一 😺"),"UTF8 roundtrip");ok(!copy.add(copy.steps.get(0)),"idempotent event import");
  copy.steps.get(0).enabled=false;ok(copy.choose(a).alert,"disabled ignored");copy.steps.get(0).enabled=true;copy.steps.get(0).rel=7;ok(copy.choose(a).index==67,"edited target applied");
  MineReplay.Step newest=step(a,1029,8);newest.id="123:2";copy.add(newest);ok(copy.choose(a).tool==1029,"latest matching demonstration wins");copy.steps.remove(1);ok(copy.choose(a).tool==1026,"delete restores old matching action");
  String event="E53,123:3,1026,64,65\n"+MineReplay.snapshot(a)+"END53\n";MineReplay.Batch batch=MineReplay.events(event+event.substring(0,75));ok(batch.steps.size()==1&&batch.consumed==event.length(),"partial event retried, confirmed frame only");ok(batch.steps.get(0).rel==4,"event native index resolves");
  ok(MineReplay.events(event.replace("64,65","64,99")).steps.isEmpty(),"mismatched grid rejected");ok(MineReplay.events(event.replace(",1026,",",6666,")).steps.isEmpty(),"invalid tool rejected");
  try{MineReplay.decode(encoded.substring(0,encoded.length()-2));throw new AssertionError("partial import");}catch(IOException expected){}
  File f=File.createTempFile("mine-replay-53",".txt");f.delete();db.save(f);copy.save(f);ok(MineReplay.read(f).steps.size()==1,"atomic persistence");ok(new File(f+".bak").isFile(),"backup before replace");f.delete();new File(f+".bak").delete();
  MineReplay.Step invalid=step(a,0,4);try{MineReplay.validate(invalid);throw new AssertionError("free on brick");}catch(IllegalArgumentException expected){}
  // A two-hit stone is two distinct pre-states, not a timed double tap.
  MinePlanner.MapData crack=map(10,0,"2:1");MineReplay.target(crack,4).res=88;MineReplay paths=new MineReplay();paths.add(step(a,1026,4));MineReplay.Step second=step(crack,1026,4);second.id="200:2";paths.add(second);paths.issued(a);ok(paths.choose(crack).index==64,"second hit matches changed crack state");
  System.out.println("MineReplay53: translation, strict map/hidden window/locks, serial progress, tool inventory/switch, edit/disable/delete, newest demo, partial events, duplicate/invalid imports, UTF8 atomic backup, two-hit states passed");
 }
}
