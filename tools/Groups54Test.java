package com.yuuki.egskip;
import java.io.*;
public class Groups54Test {
 static void ok(boolean b,String msg){if(!b)throw new AssertionError(msg);}
 static MinePlanner.MapData map(int res){return MinePlanner.parse("1:1\n100,0,0,40,30,20\n0,1,1,"+res+",1\n1,2,1,0,1\nEND46\n");}
 static MineReplay.Step step(String id,String group,int tool,int res){MineReplay.Step s=new MineReplay.Step();s.id=id;s.group=group;s.name="步骤";s.tool=tool;s.rel=0;s.before=map(res);return s;}
 public static void main(String[] args)throws Exception{
  MineReplay db=new MineReplay();db.addGroup("100","双排魔石");db.addGroup("200","石墙");db.add(step("100:11:1","100",1026,70));db.add(step("200:22:1","200",1028,80));db.add(step("100:33:2","100",1026,90));
  ok(db.count("100")==2&&db.count("200")==1,"group counts and continued session");ok(db.choose(map(70)).tool==1026&&db.choose(map(80)).tool==1028,"all enabled groups match");
  MineReplay clone=MineReplay.decode(db.encode());ok(clone.group("100").name.equals("双排魔石")&&clone.count("100")==2,"group metadata persists");clone.group("100").enabled=false;ok(clone.choose(map(70)).alert&&clone.choose(map(80)).tool==1028,"disable whole group only");clone.group("100").enabled=true;clone.group("100").name="改名";ok(clone.choose(map(70)).note.contains("改名"),"rename reflected");
  String old="PIXEL_MINE_53\nD53\t123:1\t1\t1026\t0\t"+MineReplay.hex("旧步骤")+"\n"+MineReplay.snapshot(map(70))+"END53\n";
  MineReplay migrated=MineReplay.decode(old);ok(migrated.steps.size()==1&&migrated.groups.size()==1&&migrated.count("123")==1,"v53 migration preserves old records");ok(MineReplay.decode(migrated.encode()).steps.get(0).group.equals("123"),"migrated file restarts");
  String event="E53,100:44:3,1026,0,1\n"+MineReplay.snapshot(map(77))+"END53\n";MineReplay.Batch b=MineReplay.events(event);ok(b.steps.size()==1,"grouped native frame accepted");db.add(b.steps.get(0));ok(db.count("100")==3&&db.groups.size()==2,"late/native session assigned original group");
  try{MineReplay.decode(db.encode().replace("\t100\n1:1", "\t999\n1:1"));throw new AssertionError("missing group");}catch(IOException expected){}
  db.groups.remove("100");db.retiredGroups.add("100");db.steps.removeIf(s->s.group.equals("100"));MineReplay deleted=MineReplay.decode(db.encode());ok(!deleted.add(step("100:55:9","100",1026,99)),"late event cannot resurrect deleted group");
  System.out.println("Groups54: separate maps, continue same group, whole-group enable/rename, all-group matching, v53 migration/restart, native session association, malformed group rejection passed");
 }
}
