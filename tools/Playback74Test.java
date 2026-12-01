package com.yuuki.egskip;
import java.nio.file.*;
public class Playback74Test{
 static int n;static void ok(boolean b,String why){n++;if(!b)throw new AssertionError(why);}
 static MinePlanner.Plan plan(MineReplay d,MinePlanner.MapData m){d.reset();return MineRoute56.chooseRecorded70(d,m,m,m);}
 public static void main(String[] args)throws Exception{
  Path root=Paths.get(args[0]);MineReplay db=MineReplay.read(root.resolve("fixtures70/player-record.txt").toFile());
  MinePlanner.MapData m=MinePlanner.parse(new String(Files.readAllBytes(root.resolve("fixtures74/current.txt")),"UTF-8"));
  MinePlanner.Plan p=plan(db,m);ok(p.id==1121360&&p.index==577&&p.tool==1026,"real stall resumes exact upper-route next pick: "+p.id+" "+p.note);ok(p.note.contains("96/120"),"correct group progress");
  for(int pet=9001;pet<=9003;pet++){
   MinePlanner.MapData c=MinePlanner.parse(MineReplay.snapshot(m));for(MinePlanner.Cell t:c.cells){if(MineRoute56.row(t)>=186900){t.res=123456;t.ground=2;}else if(MineRoute56.row(t)%100==99&&t.res>=9001&&t.res<=9003)t.res=pet;}
   p=plan(db,c);if(pet==9003)ok(p.alert&&p.index<0,"gold egg overrides playback in version75");else ok(p.id==1121360&&p.tool==1026,"independent next map and non-gold pet quality must not change next action");
  }
  MinePlanner.MapData bad=MinePlanner.parse(MineReplay.snapshot(m));for(MinePlanner.Cell t:bad.cells)if(t.id==1121360)t.ground=2;
  ok(plan(db,bad).alert,"current-map mismatch must still stop, never guess");
  int tools=0;for(MineReplay.Step s:db.steps)if(s.tool==1028||s.tool==1029){MinePlanner.MapData c=MinePlanner.parse(MineReplay.snapshot(s.before));int start=MineRoute56.block(c.depth);for(MinePlanner.Cell t:c.cells)if(MineRoute56.block(MineRoute56.row(t))!=start&&MineRoute56.row(t)%100!=99){t.ground=2;t.res=654321;}
   p=plan(db,c);MinePlanner.Cell expected=MineReplay.target(c,s.rel);ok(p.tool==s.tool&&p.id==expected.id,"tool must replay without comparing adjacent random map");tools++;
  }
  ok(tools==33,"all tool demonstrations covered");System.out.println("Playback74 PASS: "+n+" assertions; real stalled group2 step96, neighbouring-map mutations, reward-quality changes, 33 tools, current-map mismatch barrier.");
 }
}
