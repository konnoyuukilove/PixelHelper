package com.yuuki.egskip;
import java.io.*;import java.nio.file.*;import java.util.*;
public class Recovery104Test {
 static int checks;
 static void ok(boolean b,String s){checks++;if(!b)throw new AssertionError(s);}
 static MinePlanner.MapData read(Path d,String n)throws Exception{return MinePlanner.parse(new String(Files.readAllBytes(d.resolve(n)),"UTF-8"));}
 static MinePlanner.MapData copy(MinePlanner.MapData m){return MinePlanner.parse(MineReplay.snapshot(m));}
 static MinePlanner.Plan plan(MineReplay d,MinePlanner.MapData m,MinePlanner.MapData w){d.reset();return MineRoute56.chooseRecorded70(d,m,w,w);}
 public static void main(String[] args)throws Exception {
  Path path=Paths.get(args[0]);MineReplay db=MineReplay.read(path.resolve("player-record.txt").toFile());
  MinePlanner.MapData m=read(path,"current.txt"),w=read(path,"full.txt");String encoded=db.encode();
  MinePlanner.Plan p=plan(db,m,w);System.out.println("Actual uploaded state: "+p.note+" grid="+p.id+" index="+p.index+" tool="+p.tool);
  ok(p.id==1154757&&p.index==380&&p.tool==1029&&!p.alert,"actual recorded bomb resumes after one acknowledged extra dig and one-row depth change");
  ok(encoded.equals(db.encode()),"recording never changed");
  MineReplay.Step expected=null;for(MineReplay.Step s:db.steps)if(s.id.equals("1794524933443:1794524934313:316"))expected=s;
  ok(expected!=null,"recorded next step exists");
  // All other enabled groups remain unable to explain this observed state.
  for(String group:db.groups.keySet()){db.replayGroup=group;db.revision++;p=plan(db,m,w);if(group.equals(expected.group))ok(p.id==1154757&&p.tool==1029,"chosen recorded group resumes");else ok(p.index<0,"wrong group cannot gain a guessed action");}db.replayGroup="";db.revision++;
  // Any intact terrain or resource change must still reject this recovery.
  for(int[] mutation:new int[][]{{1154757,2,18},{1154757,1,7},{1154725,1,7},{1154729,2,99},{1154758,0,99}}){
   MinePlanner.MapData changed=copy(m);for(MinePlanner.Cell c:changed.cells)if(c.id==mutation[0]){c.ground=mutation[1];c.res=mutation[2];}
   ok(plan(db,changed,w).index<0,"terrain/resource/target mismatch still stops: "+mutation[0]);
  }
  MinePlanner.MapData gold=copy(m);gold.cells.get(0).res=9003;ok(plan(db,gold,w).alert&&plan(db,gold,w).note.contains("金蛋"),"gold egg still stops");
  MinePlanner.MapData tools=copy(m);tools.allowTools=false;tools.fallbackPicks=false;ok(plan(db,tools,w).index<0,"disabled recorded tool cannot be spent");
  MinePlanner.MapData poor=copy(m);poor.areaTools=0;poor.fallbackPicks=false;ok(plan(db,poor,w).index<0,"empty bomb inventory still stops");
  int exact=0;for(MineReplay.Step step:db.steps){MinePlanner.MapData before=copy(step.before);MinePlanner.Plan original=plan(db,before,before);if(original.index>=0){MinePlanner.Cell target=MineReplay.target(before,step.rel);ok(original.id==target.id&&original.tool==step.tool,"all original recorded targets/tools preserved: "+step.id);exact++;}}
  ok(exact>=380,"at least 380 actual original record states remain executable");
  MinePlanner.MapData extra=copy(m);for(MinePlanner.Cell c:extra.cells)if(c.id==1154731){c.ground=0;c.res=0;}ok(plan(db,extra,w).id==1154757,"multiple earlier-certified holes preserve the recorded next target");
  MinePlanner.MapData partial=copy(m);while(partial.cells.size()>12)partial.cells.remove(partial.cells.size()-1);ok(plan(db,partial,partial).index<0,"fewer than 24 intact cells without a saved identity cannot authorize recovery");
  MineReplay conflict=MineReplay.decode(db.encode());conflict.addGroup("999104","冲突录制");MineReplay.Step duplicate=new MineReplay.Step();duplicate.id="999104:1";duplicate.group="999104";duplicate.name="冲突动作";duplicate.before=copy(expected.before);duplicate.tool=1029;duplicate.rel=expected.rel+2;conflict.add(duplicate);ok(plan(conflict,m,w).index<0,"conflicting recovered next targets cannot consume a guessed bomb");
  db.reset();db.playGroup70=expected.group;db.playSource70=186100;db.playStart70=192400;ok(MineRoute56.chooseRecorded70(db,m,w,w).id==1154757,"already pinned production route also resumes");
  // Repeated planner polls cannot repeat an acknowledged bomb.
  db.reset();p=MineRoute56.chooseRecorded70(db,m,w,w);ok(p.id==1154757,"first actual plan");db.issued(copy(m));
  for(int n=0;n<20;n++){MinePlanner.MapData unchanged=copy(m);unchanged.nonce="1796115000:"+n;ok(MineRoute56.chooseRecorded70(db,unchanged,w,w).index<0,"no duplicate acknowledged bomb");}
  System.out.println("Recovery104 PASS: "+checks+" checks on user's 415 recordings and actual stalled depth192460; recorded bomb1154757/index380; mismatch, group, gold, inventory and ACK guards.");
 }
}
