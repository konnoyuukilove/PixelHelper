package com.yuuki.egskip;
import java.nio.file.*;import java.util.*;
public class Recovery106Test {
 static int checks;static void ok(boolean b,String s){checks++;if(!b)throw new AssertionError(s);}
 static MinePlanner.MapData read(Path r,String n)throws Exception{return MinePlanner.parse(new String(Files.readAllBytes(r.resolve(n)),"UTF-8"));}
 static MinePlanner.MapData copy(MinePlanner.MapData m){return MinePlanner.parse(MineReplay.snapshot(m));}
 static MinePlanner.Cell cell(MinePlanner.MapData m,int id){for(MinePlanner.Cell c:m.cells)if(c.id==id)return c;return null;}
 static MinePlanner.Plan choose(MineReplay db,MinePlanner.MapData m,MinePlanner.MapData full){return MineRoute56.chooseRecorded70(db,m,full,full);}
 public static void main(String[] args)throws Exception{
  Path root=Paths.get(args[0]);MineReplay db=MineReplay.read(root.resolve("fixtures104/player-record.txt").toFile());String saved=db.encode();
  MinePlanner.MapData current=read(root.resolve("fixtures106"),"current.txt"),full=read(root.resolve("fixtures106"),"full.txt");
  MinePlanner.Plan p=choose(db,current,full);System.out.println("Actual192679: "+p.note+" grid="+p.id+" index="+p.index+" tool="+p.tool);
  ok(p.id==1156040&&p.index==427&&p.tool==1026,"actual stalled map resumes first unfinished original chest pick");
  ok(saved.equals(db.encode()),"saved recording unchanged");
  // Simulate only observed recorded server transitions, never invented blast footprints.
  int[] expectedIds={1156040,1156042,1156065,1156083};int[] expectedTools={1026,1029,1029,1026};
  Map<Integer,MinePlanner.Cell> live=new HashMap<Integer,MinePlanner.Cell>();for(MinePlanner.Cell c:full.cells)live.put(c.id,c);for(MinePlanner.Cell c:current.cells)live.put(c.id,c);
  int continued=0;for(int action=0;action<30&&current.depth<192690;action++){
   p=choose(db,current,full);ok(p.index>=0&&!p.alert,"continuous original action remains executable at depth"+current.depth+" "+p.note);if(action<4)ok(p.id==expectedIds[action]&&p.tool==expectedTools[action],"recorded continuation step"+action+" "+p.note+" "+p.id);continued++;
   int ordinal=Integer.parseInt(p.note.split(" · ")[1].split("/")[0]);MineReplay.Step step=null,next=null;int inGroup=0;
   for(int i=0;i<db.steps.size();i++){MineReplay.Step s=db.steps.get(i);if(!s.group.equals("1794741975633"))continue;if(++inGroup!=ordinal)continue;step=s;next=i+1<db.steps.size()?db.steps.get(i+1):null;break;}
   ok(step!=null&&MineReplay.target(step.before,step.rel).id+36000==p.id&&(step.tool==p.tool||p.tool==0&&step.tool==1026),"every plan references the actual recorded ordinal and tool");
   ok(step!=null&&next!=null,"real observed next-state available");
   db.issued(copy(current));for(int n=0;n<10;n++){MinePlanner.MapData same=copy(current);same.nonce="1796116800:"+(action*10+n);ok(choose(db,same,full).index<0,"ACK without map update never repeats a tool");}
   Map<Integer,MinePlanner.Cell> after=new HashMap<Integer,MinePlanner.Cell>();for(MinePlanner.Cell c:next.before.cells)after.put(c.id,c);
   for(MinePlanner.Cell before:step.before.cells){MinePlanner.Cell post=after.get(before.id),now=live.get(before.id+36000);if(post==null||now==null)continue;
    if(before.ground!=post.ground||before.res!=post.res){now.ground=Math.min(now.ground,post.ground);if(post.res==0)now.res=0;}
    now.unlocked=Math.max(now.unlocked,post.unlocked);
   }
   if(p.tool==1026)current.picks--;else if(p.tool==1029)current.areaTools--;
   current.depth=Math.max(current.depth,next.before.depth+6000);current.snap=current.depth-192602;
   current.cells.clear();for(MinePlanner.Cell tile:live.values())if(tile.index>=(current.snap-6)*6&&tile.index<(current.snap+12)*6)current.cells.add(tile);
   java.util.Collections.sort(current.cells,new java.util.Comparator<MinePlanner.Cell>(){public int compare(MinePlanner.Cell a,MinePlanner.Cell b){return Integer.compare(a.index,b.index);}});
   full.cells.clear();full.cells.addAll(live.values());
   current.nonce="1796116900:"+action;
  }
  ok(continued>=12&&current.depth>=192690,"continuous replay passes twelve actions and reaches depth192690");
  // Full-template reconstruction survives reconnect and missing original history.
  db.reset();MinePlanner.MapData restart=read(root.resolve("fixtures106"),"current.txt");ok(choose(db,restart,read(root.resolve("fixtures106"),"full.txt")).id==1156040,"reconnect preserves continuation");
  for(String group:db.groups.keySet()){db.reset();db.replayGroup=group;db.revision++;p=choose(db,restart,read(root.resolve("fixtures106"),"full.txt"));ok(group.equals("1794741975633")?p.id==1156040:p.index<0,"wrong explicit group cannot borrow another route");}db.replayGroup="";db.revision++;
  full=read(root.resolve("fixtures106"),"full.txt");
  MinePlanner.MapData bad=copy(restart);cell(bad,1156040).res=999;db.reset();ok(choose(db,bad,full).index<0,"unknown changed intact resource rejects map");
  MinePlanner.MapData gold=copy(restart);cell(gold,1156040).res=9003;db.reset();ok(choose(db,gold,full).alert&&choose(db,gold,full).note.contains("金蛋"),"gold stops all continuation");
  MinePlanner.MapData empty=copy(restart);empty.picks=0;db.reset();ok(choose(db,empty,full).index<0,"no picks cannot skip recorded chest action");
  ok(saved.equals(db.encode()),"all continuation tests preserve stored recordings");
  System.out.println("Recovery106 PASS: "+checks+" checks; "+continued+" continuous actions to depth"+current.depth+"; actual192679 chest/pick, two useful recorded bombs with empty centers, next picks; ACK/reconnect/group/gold/inventory barriers.");
 }
}
