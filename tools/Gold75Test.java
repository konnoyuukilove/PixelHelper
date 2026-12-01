package com.yuuki.egskip;
import java.nio.file.*;import java.util.*;
public class Gold75Test{
 static int n;static void ok(boolean v,String why){n++;if(!v)throw new AssertionError(why);}
 static MinePlanner.MapData copy(MinePlanner.MapData m){return MinePlanner.parse(MineReplay.snapshot(m));}
 public static void main(String[] args)throws Exception{
  MineReplay db=MineReplay.read(Paths.get(args[0],"fixtures70/player-record.txt").toFile());
  for(int tool:new int[]{1026,1028,1029}){
   MineReplay.Step s=null;for(MineReplay.Step step:db.steps)if(step.tool==tool){s=step;break;}
   MinePlanner.MapData original=copy(s.before);db.reset();MinePlanner.Plan base=MineRoute56.chooseRecorded70(db,original,original,original);ok(base.tool==tool&&base.index>=0,"baseline recorded action");
   for(int ground:new int[]{0,1,2})for(int unlocked:new int[]{0,1}){
    MinePlanner.MapData m=copy(original);MinePlanner.Cell egg=m.cells.get(0);egg.res=9003;egg.ground=ground;egg.unlocked=unlocked;m.goldPriority58=0;
    db.reset();MinePlanner.Plan p=MineRoute56.chooseRecorded70(db,m,m,m);ok(p.alert&&p.index<0&&p.note.contains("金蛋"),"strict replay stops even locked/intact/outside footprint or old skip setting");
    db.issued(m);p=MineRoute56.chooseRecorded70(db,m,m,m);ok(p.alert&&p.index<0,"egg check precedes stale/sent state handling");
    Map<Integer,Integer> priorities=new HashMap<Integer,Integer>();priorities.put(MinePlanner.GOLD,0);
    p=MinePlanner.choose(m,Collections.<Integer,Integer>emptyMap(),priorities);ok(p.alert&&p.index<0,"ordinary mode raw gold ID bypasses labels and skip priority");
    p=MineRoute56.choose(db,m,m,m);ok(p.alert&&p.index<0,"legacy fallback also stops");
   }
   // Removing the egg and restoring the current actual state resumes the exact
   // previously demonstrated action, without toggling or altering the record.
   db.reset();MinePlanner.Plan resumed=MineRoute56.chooseRecorded70(db,original,original,original);ok(resumed.id==base.id&&resumed.tool==base.tool,"manual processing resumes recorded route");
  }
  MinePlanner.MapData checkpoint=copy(db.steps.get(195).before);MinePlanner.Cell pet=null;for(MinePlanner.Cell c:checkpoint.cells)if(c.res>=9001&&c.res<=9003&&c.row()%100==99){pet=c;break;}
  ok(pet!=null,"real route contains checkpoint pet");db.reset();MinePlanner.Plan wanted=MineRoute56.chooseRecorded70(db,checkpoint,checkpoint,checkpoint);ok(wanted.index>=0,"checkpoint has next recorded action");
  pet.res=9003;ok(MineRoute56.chooseRecorded70(db,checkpoint,checkpoint,checkpoint).alert,"checkpoint gold pauses before next pick");
  pet.res=0;pet.ground=0;MinePlanner.Plan afterCatch=MineRoute56.chooseRecorded70(db,checkpoint,checkpoint,checkpoint);ok(afterCatch.id==wanted.id&&afterCatch.tool==wanted.tool,"actual cleared pet cell resumes same next recorded action without toggling or re-recording");
  MinePlanner.MapData custom=copy(db.steps.get(0).before);custom.cells.get(0).res=76543;Map<Integer,Integer> labels=new HashMap<Integer,Integer>();labels.put(76543,MinePlanner.GOLD);ok(MinePlanner.choose(custom,labels).alert,"custom calibrated gold IDs stop too");
  ok(!MinePlanner.priorityEditable(MinePlanner.GOLD)&&MinePlanner.priority(MinePlanner.GOLD,Collections.singletonMap(MinePlanner.GOLD,0))==5,"UI fixed-stop policy overrides legacy skip preference");
  System.out.println("Gold75 PASS: "+n+" assertions; both modes, picks/drill/bomb, locked/intact eggs, old skip setting, pending operation, labelled IDs, resume without re-recording.");
 }
}
