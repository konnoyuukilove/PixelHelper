package com.yuuki.egskip;
import java.nio.file.*;import java.util.*;
public class Playback77Test{
 static int n;static void ok(boolean v,String reason){n++;if(!v)throw new AssertionError(reason);}
 static MinePlanner.MapData copy(MinePlanner.MapData m){return MinePlanner.parse(MineReplay.snapshot(m));}
 static MinePlanner.Plan plan(MineReplay d,MinePlanner.MapData m){d.reset();return MineRoute56.chooseRecorded70(d,m,m,m);}
 public static void main(String[]args)throws Exception{
  Path dir=Paths.get(args[0]);MineReplay db=MineReplay.read(dir.resolve("player-record.txt").toFile());ok(db.steps.size()==415,"latest415 actions");ok(db.groups.size()==4,"latest4 maps");MinePlanner.MapData m=MinePlanner.parse(new String(Files.readAllBytes(dir.resolve("current.txt")),"UTF-8"));
  MinePlanner.Plan p=plan(db,m);ok(p.id==1122232&&p.index==105&&p.tool==1026&&p.note.contains("40/110"),"actual stall resumes demonstrated next pick: "+p.note);
  String expectedGroup=db.steps.get(344).group;
  db.replayGroup=expectedGroup;db.revision++;
  ok(plan(db,m).id==1122232,"selected group supplies the recorded action");
  String otherGroup=db.groups.keySet().stream().filter(id->!id.equals(expectedGroup)).findFirst().get();
  db.replayGroup=otherGroup;db.revision++;
  ok(MineRoute56.routes(db).stream().allMatch(route->route.group.equals(otherGroup)),"no fallback to another group");
  db.replayGroup="";db.revision++;
  ok(plan(db,m).id==1122232,"all-groups matching restored");
  MineReplay.Step source=db.steps.get(344);MinePlanner.Cell originalPet=null,livePet=null;int differences=0;Map<Integer,MinePlanner.Cell> live=new HashMap<Integer,MinePlanner.Cell>();for(MinePlanner.Cell c:m.cells){live.put(c.id,c);if(c.id==1122300)livePet=c;}
  for(MinePlanner.Cell old:source.before.cells){MinePlanner.Cell c=live.get(old.id+600);if(c!=null&&(c.ground!=old.ground||c.res!=old.res)){differences++;originalPet=old;}}
  ok(differences==1&&originalPet.res==9001&&livePet.res==9002&&livePet.row()%100==49,"single mismatch is ordinary-map pet tier, not a hundred-row reward");
  MineReplay.Batch events=MineReplay.events(new String(Files.readAllBytes(dir.resolve("player-events.log")),"UTF-8"));boolean confirmed=false;for(MineReplay.Step e:events.steps)if(e.id.equals(source.id))confirmed=true;ok(confirmed,"actual next action has raw ACK-confirmed recording evidence");
  for(int res:new int[]{9001,9002,9003,0,9999}){MinePlanner.MapData changed=copy(m);for(MinePlanner.Cell c:changed.cells)if(c.id==1122300)c.res=res;p=plan(db,changed);if(res==9003)ok(p.alert&&p.note.contains("金蛋")&&p.index<0,"gold must always stop");else if(res==9999)ok(p.alert&&p.index<0,"unrecognized non-pet replacement is not normalized");else ok(p.id==1122232&&p.tool==1026,"same route after non-gold pet tier/manual capture");}
  for(int variant=0;variant<3;variant++){MinePlanner.MapData changed=copy(m);for(MinePlanner.Cell c:changed.cells)if(variant==0&&c.id==1122232)c.ground=2;else if(variant==1&&c.id==1122232)c.res=21;else if(variant==2&&c.id==1122300)c.ground=1;ok(plan(db,changed).alert,"real terrain/resource/progress mismatch must still stop");}
  int changedCases=0,actions=0,gold=0;for(MineReplay.Step step:db.steps){MinePlanner.MapData before=copy(step.before);MinePlanner.Plan base=plan(db,before);boolean hasGold=MinePlanner.goldStop75(before,Collections.<Integer,Integer>emptyMap())!=null;if(hasGold){ok(base.alert,"all real gold states stop");gold++;continue;}if(base.index>=0){actions++;MinePlanner.Cell expected=MineReplay.target(step.before,step.rel);ok(base.id==expected.id&&base.tool==step.tool,"each latest saved pre-state replays its own recorded target and tool: "+step.id+" "+base.note);}boolean mutated=false;for(MinePlanner.Cell c:before.cells)if(c.res==9001||c.res==9002){c.res=c.res==9001?9002:9001;mutated=true;}if(mutated){MinePlanner.Plan changed=plan(db,before);ok(changed.id==base.id&&changed.tool==base.tool&&changed.alert==base.alert,"pet tier never changes recorded operation/progress");changedCases++;}}
  ok(actions>300&&changedCases>100,"latest map collection broadly exercised");System.out.println("Playback77 PASS: "+n+" assertions; actual stalled group4 step40/110 restored to grid1122232, index105, pick; latest415 states, "+actions+" executable, "+changedCases+" ordinary/blue pet mutations, "+gold+" gold pauses; terrain/progress/unknown barriers retained. JVM simulation, not phone execution.");
 }
}
