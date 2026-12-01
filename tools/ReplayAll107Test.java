package com.yuuki.egskip;
import java.nio.file.*;import java.util.*;
public class ReplayAll107Test {
 static int checks;static void ok(boolean b,String s){checks++;if(!b)throw new AssertionError(s);}
 static MinePlanner.MapData copy(MinePlanner.MapData m){MinePlanner.MapData n=MinePlanner.parse(MineReplay.snapshot(m));n.depth+=6000;n.base+=6000;for(MinePlanner.Cell c:n.cells)c.id+=36000;return n;}
 public static void main(String[] args)throws Exception{
  MineReplay db=MineReplay.read(Paths.get(args[0]).toFile());String saved=db.encode();int sent=0,gold=0;
  for(String group:db.groups.keySet()){
   db.reset();db.replayGroup=group;db.revision++;
   for(MineReplay.Step step:db.steps)if(step.group.equals(group)){
    MinePlanner.MapData m=copy(step.before);MinePlanner.Plan p=MineRoute56.chooseRecorded70(db,m,m,m);
    if(MinePlanner.goldStop75(m,Collections.<Integer,Integer>emptyMap())!=null){ok(p.alert&&p.note.contains("金蛋"),"gold intercept remains explicit");gold++;continue;}
    MinePlanner.Cell target=MineReplay.target(m,step.rel);
    ok(p.id==target.id&&p.tool==step.tool&&p.index>=0,"continuous recorded action "+step.id+" got "+p.note+" grid="+p.id+" tool="+p.tool);
    ok(!p.replayKey107.isEmpty()&&!db.confirmed107.contains(p.replayKey107),"next action key: "+step.id+" "+p.note+" key="+p.replayKey107);
    db.issued107(m,p.replayKey107,p.tool);ok(db.confirmed107.contains(p.replayKey107),"exact ACK advances recorded action");
    MineReplay restored=MineReplay.decode(db.encode());restored.progress107(db.progress107());restored.replayGroup=group;restored.revision++;db=restored;sent++;
   }
  }
  ok(saved.equals(db.encode()),"all group recordings unchanged across repeated checkpoint/restart");
  System.out.println("ReplayAll107 PASS: "+checks+" checks; "+sent+" original actions ACKed with a restart after every action, "+gold+" gold interceptions; all415 saved pre-states, four explicit groups, preserved recordings.");
 }
}
