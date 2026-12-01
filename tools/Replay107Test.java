package com.yuuki.egskip;
import java.nio.file.*;import java.util.*;
public class Replay107Test {
 static int checks;static void ok(boolean b,String s){checks++;if(!b)throw new AssertionError(s);}
 static MinePlanner.MapData copy(MinePlanner.MapData m,int rows){MinePlanner.MapData n=MinePlanner.parse(MineReplay.snapshot(m));n.depth+=rows;n.base+=rows;for(MinePlanner.Cell c:n.cells)c.id+=rows*6;return n;}
 static MinePlanner.Plan choose(MineReplay db,MinePlanner.MapData m,MinePlanner.MapData w){return MineRoute56.chooseRecorded70(db,m,w,w);}
 static MinePlanner.MapData full(MineReplay db,MinePlanner.MapData m){
  MinePlanner.MapData f=new MinePlanner.MapData();Map<Integer,MinePlanner.Cell> cells=new TreeMap<Integer,MinePlanner.Cell>();int start=MineRoute56.block(m.depth),base=m.cells.get(0).id-m.cells.get(0).index;
  for(MineRoute56.Route r:MineRoute56.routes(db))if(r.group.equals("1794741975633")&&r.source==186600)for(Map.Entry<Integer,MineRoute56.Tile> e:r.tiles.entrySet()){
   int pos=e.getKey();MinePlanner.Cell c=new MinePlanner.Cell();c.id=(start+pos/6)*6+pos%6+1;c.index=c.id-base;c.ground=e.getValue().ground;c.res=e.getValue().res;c.unlocked=1;cells.put(c.id,c);
  }
  for(MinePlanner.Cell c:m.cells)cells.put(c.id,c);f.cells.addAll(cells.values());return f;
 }
 public static void main(String[] args)throws Exception{
  MineReplay db=MineReplay.read(Paths.get(args[0]).resolve("fixtures104/player-record.txt").toFile());MineReplay.Step missing=null,next=null;
  for(MineReplay.Step s:db.steps){if(s.id.endsWith(":559"))missing=s;if(s.id.endsWith(":560"))next=s;}
  ok(missing!=null&&next!=null,"real empty-center drill and following recorded pick exist");
  // Simulate a recording truncated immediately after an acknowledged range request.
  // Disabled entries still supply immutable map identity, never executable actions.
  for(MineReplay.Step s:db.steps)s.enabled=s==missing||s==next;
  db.steps.remove(missing);db.steps.add(missing);db.revision++;
  MinePlanner.MapData m=copy(missing.before,6000);m.depth--;m.snap--;m.nonce="1796121000:1";MinePlanner.MapData w=full(db,m);
  String recording=db.encode();MinePlanner.Plan p=choose(db,m,w);
  System.out.println("Missing recorded after-state: "+p.note+" target="+p.id+" tool="+p.tool);
  ok(p.id==MineReplay.target(m,missing.rel+6).id&&p.tool==1028&&!p.alert,"original empty-center drill executes even without a recorded after-state");
  String key=p.replayKey107;ok(!key.isEmpty()&&db.confirmed107.isEmpty(),"writing a plan never completes a replay step");
  for(int i=0;i<10;i++){MinePlanner.Plan again=choose(db,m,w);ok(again.replayKey107.equals(key)&&db.confirmed107.isEmpty(),"unacknowledged planning never advances cursor");}
  db.issued107(m,key,1028);ok(db.confirmed107.contains(key),"matching native ACK completes exact recorded step");
  String progress=db.progress107();MineReplay restored=MineReplay.decode(db.encode());restored.progress107(progress);restored.resetRuntime107();
  ok(restored.confirmed107.contains(key),"progress survives encode/load and explicit reconnect");
  MinePlanner.MapData unchanged=copy(m,0);unchanged.nonce="1796121001:2";unchanged.lineTools--;
  p=choose(restored,unchanged,w);ok(!(p.index>=0&&p.tool==1028&&p.replayKey107.equals(key)),"confirmed and consumed drill cannot repeat even if terrain remains unchanged");
  MinePlanner.MapData settled=copy(next.before,6000);settled.nonce="1796121002:3";MinePlanner.MapData afterWorld=full(restored,settled);
  p=choose(restored,settled,afterWorld);ok(p.id==MineReplay.target(settled,next.rel).id&&p.tool==1026,"real next recorded state advances to following original pick");
  // The same recording is valid again in the next independent hundred-layer map.
  restored.resetRuntime107();MinePlanner.MapData newMap=copy(m,100);newMap.nonce="1796121100:1";
  p=choose(restored,newMap,full(restored,newMap));ok(p.tool==1028&&!p.replayKey107.equals(key),"new absolute map does not inherit old completed actions");
  // Invalid/partial ledger data is not accepted as an ACK.
  MineReplay corrupt=MineReplay.decode(db.encode());corrupt.progress107("bad\nA\t"+key);ok(corrupt.confirmed107.isEmpty(),"invalid ledger cannot skip actions");
  ok(recording.equals(db.encode()),"planning, ACK and progress persistence preserve original recordings");
  System.out.println("Replay107 PASS: "+checks+" checks; missing-after empty-center action, ACK-only cursor, durable reconnect, consumed-tool no-repeat, following recorded pick and independent next map.");
 }
}
