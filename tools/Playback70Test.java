package com.yuuki.egskip;
import java.io.*;import java.nio.file.*;import java.util.*;
public class Playback70Test{
 static int assertions;static void ok(boolean b,String s){assertions++;if(!b)throw new AssertionError(s);}
 static MinePlanner.MapData copy(MinePlanner.MapData m,int rows){MinePlanner.MapData n=MinePlanner.parse(MineReplay.snapshot(m));n.depth+=rows;n.base+=rows;for(MinePlanner.Cell c:n.cells)c.id+=rows*6;return n;}
 static MinePlanner.Plan choose(MineReplay d,MinePlanner.MapData m){return MineRoute56.chooseRecorded70(d,m,m,m);}
 public static void main(String[] a)throws Exception{
  Path dir=Paths.get(a[0]);MineReplay d=MineReplay.read(dir.resolve("player-record.txt").toFile());ok(d.steps.size()==220,"all 220 saved actions");
  MineReplay.Batch events=MineReplay.events(new String(Files.readAllBytes(dir.resolve("player-events.log")),"UTF-8"));Set<String> ids=new HashSet<String>();for(MineReplay.Step e:events.steps)ids.add(e.id);for(MineReplay.Step s:d.steps)ok(ids.contains(s.id),"ACK-confirmed raw event exists: "+s.id);
  int ranges=0,upper=0;for(MineReplay.Step s:d.steps){d.reset();MinePlanner.MapData m=copy(s.before,0);MinePlanner.Cell t=MineReplay.target(m,s.rel);MinePlanner.Plan p=choose(d,m);ok(p.tool==s.tool&&p.id==t.id,"exact native state action: "+s.id+" "+p.note);if(s.tool==1028||s.tool==1029)ranges++;if(t.row()<m.depth)upper++;}
  ok(ranges==33&&upper>0,"33 range actions and upper pickups are covered");
  // Sequential full-map replay after translation. Keep the pinned source as
  // snapshots change: no mixing the later partial demonstration into a route.
  int sequential=0;for(String g:d.groups.keySet()){
   d.reset();int source=-1;for(MineReplay.Step s:d.steps)if(s.group.equals(g)){
    int b=MineRoute56.block(s.before.depth);if(source<0)source=b;if(b!=source)continue;
    MinePlanner.MapData m=copy(s.before,1000);MinePlanner.Plan p=choose(d,m);MinePlanner.Cell t=MineReplay.target(m,s.rel);ok(p.tool==s.tool&&p.id==t.id,"translated continuous action: "+s.id+" "+p.note);sequential++;
   }
  }
  ok(sequential>190,"complete routes tested continuously");
  d.reset();MinePlanner.MapData current=MinePlanner.parse(new String(Files.readAllBytes(dir.resolve("current.txt")),"UTF-8")),world=MinePlanner.parse(new String(Files.readAllBytes(dir.resolve("full.txt")),"UTF-8"));MinePlanner.Plan resumed=MineRoute56.chooseRecorded70(d,current,world,world);MineReplay.Step expected=d.steps.get(147);MinePlanner.Cell e=MineReplay.target(expected.before,expected.rel);ok(resumed.tool==1026&&resumed.id==e.id+600,"actual stalled current snapshot resumes recorded group2 step48: "+resumed.note);
  d.reset();MinePlanner.MapData reconnect=copy(d.steps.get(132).before,1000);MinePlanner.Cell reconnectTarget=MineReplay.target(reconnect,d.steps.get(132).rel);ok(choose(d,reconnect).id==reconnectTarget.id,"reconnect keeps full route instead of later partial conflicting bomb");
  MineReplay.Step range=d.steps.get(35);d.reset();MinePlanner.MapData before=copy(range.before,0);ok(MineReplay.target(before,range.rel).ground==0,"empty-center bomb regression");ok(choose(d,before).tool==1029,"empty-center recorded bomb executes without invented after-state");d.issued(before);ok(choose(d,before).index<0,"same nonce waits and never repeats bomb");before.nonce="2999999999:1";ok(choose(d,before).index<0&&!choose(d,before).alert,"new nonce with old state waits for settlement");d.sentAt70-=3000;ok(choose(d,before).index<0&&!choose(d,before).alert&&!d.sentNonce.isEmpty(),"delayed map update keeps ACK barrier without permanent pause or duplicate consumption");
  MinePlanner.MapData afterDelay=copy(d.steps.get(36).before,0);afterDelay.nonce="3000000000:2";ok(choose(d,afterDelay).index>=0&&d.sentNonce.isEmpty(),"late map update automatically resumes the next recorded operation");
  d.reset();before=copy(range.before,0);before.allowTools=false;before.fallbackPicks=false;ok(choose(d,before).alert,"disabled tool without fallback pauses");before.fallbackPicks=true;ok(choose(d,before).tool==1026,"explicit pick fallback never spends a bomb");
  d.reset();MinePlanner.MapData bad=copy(d.steps.get(8).before,0);for(MinePlanner.Cell c:bad.cells)if(c.ground>0){c.res=777777;break;}ok(choose(d,bad).alert,"unrecorded altered terrain pauses without detour");
  d.reset();MinePlanner.MapData poor=copy(d.steps.get(0).before,0);poor.picks=0;ok(choose(d,poor).alert,"empty picks pause");poor.picks=1;ok(choose(d,poor).tool==1026,"pick refill resumes without purchase");
  // One-pick downward opening versus a two-pick branch reaching a deeper row.
  MinePlanner.MapData descent=new MinePlanner.MapData();descent.nonce="1";descent.depth=10;descent.snap=0;descent.picks=10;descent.fastDescent=true;descent.allowTools=false;
  for(int[] v:new int[][]{{61,0,1},{67,1,1},{68,2,1},{74,0,0}}){MinePlanner.Cell c=new MinePlanner.Cell();c.id=v[0];c.index=c.id-61;c.ground=v[1];c.unlocked=v[2];descent.cells.add(c);}
  MinePlanner.Plan cheap=MinePlanner.choose(descent,Collections.<Integer,Integer>emptyMap());ok(cheap.id==67&&cheap.tool==1026,"advance via one pick instead of two-pick deeper detour: "+cheap.id);
  System.out.println("Playback70 PASS: "+assertions+" assertions; 220 exact states; "+sequential+" continuous translated states; 33 tools; real stalled snapshot; resource/nonce/inventory/cheap-downward regressions. JVM simulation, not phone execution.");
 }
}
