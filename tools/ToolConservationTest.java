package com.yuuki.egskip;
import java.util.*;
public class ToolConservationTest {
 static Map<Integer,Integer> labels=new HashMap<Integer,Integer>();
 static MinePlanner.Cell cell(int id,int ground,int kind,int unlock){MinePlanner.Cell c=new MinePlanner.Cell();c.id=id;c.index=id-1;c.ground=ground;c.res=kind;c.unlocked=unlock;return c;}
 static MinePlanner.MapData map(MinePlanner.Cell...cells){MinePlanner.MapData m=new MinePlanner.MapData();m.nonce="1:1";m.fastDescent=true;m.picks=100;m.lineTools=1000;m.areaTools=1000;m.cells.addAll(Arrays.asList(cells));return m;}
 static void ok(boolean b,String message){if(!b)throw new AssertionError(message);}
 static void pick(MinePlanner.MapData m,String message){MinePlanner.Plan p=MinePlanner.choose(m,labels);ok(p.tool==1026&&p.index>=0,message+": "+p.note+" tool="+p.tool);}
 public static void main(String[] args){for(int k=1;k<MinePlanner.LABELS.length;k++)labels.put(k,k);
  ArrayList<MinePlanner.Cell> corridor=new ArrayList<MinePlanner.Cell>();corridor.add(cell(1,0,0,1));for(int id=7;id<=61;id+=6)corridor.add(cell(id,1,0,id==7?1:0));MinePlanner.MapData m=map(corridor.toArray(new MinePlanner.Cell[0]));
  // Ten acknowledged normal-brick map updates must consume ten picks and no
  // explosives, even with a huge consumable inventory and a deep corridor.
  for(int step=0;step<10;step++){MinePlanner.Plan p=MinePlanner.choose(m,labels);ok(p.tool==1026,"ordinary descent must use picks at step "+step);MinePlanner.Cell hit=m.cells.get(p.index/6);ok(hit.id==p.id,"test corridor identity");hit.ground=0;for(MinePlanner.Cell c:m.cells)if(c.id==hit.id+6)c.unlocked=1;m.picks--;}
  ok(m.picks==90&&m.lineTools==1000&&m.areaTools==1000,"normal descent preserves rare tools");
  m=map(cell(1,1,MinePlanner.TOOL,1),cell(2,1,0,1),cell(7,1,0,1),cell(8,1,0,0),cell(13,1,0,0));pick(m,"one tool pickup is not an excuse to burn another tool");
  m=map(cell(1,1,MinePlanner.MAGIC_L,1),cell(2,1,MinePlanner.COIN_L,1));pick(m,"two one-pick rewards are cheap enough to mine");
  m=map(cell(1,2,0,1),cell(7,1,0,0));pick(m,"one full stone is not a difficult route");
  m=map(cell(1,2,MinePlanner.CRACKED,1),cell(7,2,MinePlanner.CRACKED,0),cell(13,2,MinePlanner.CRACKED,0),cell(19,2,MinePlanner.CRACKED,0));pick(m,"cracked stones count as one remaining pick, not a hard wall");
  m=map(cell(1,1,0,1),cell(7,1,0,0),cell(13,1,0,0),cell(2,2,0,0),cell(8,2,0,0),cell(14,2,0,0));pick(m,"off-route stone volume must not inflate the tool benefit");
  m=map(cell(1,2,MinePlanner.MAGIC_L,1),cell(2,2,MinePlanner.COIN_L,1));MinePlanner.Plan p=MinePlanner.choose(m,labels);ok((p.tool==1028||p.tool==1029)&&p.note.startsWith("多资源集中"),"two expensive rewards permit a justified blast");
  m=map(cell(1,1,MinePlanner.MAGIC_L,1),cell(2,1,MinePlanner.COIN_L,1),cell(7,1,MinePlanner.PICK,1));p=MinePlanner.choose(m,labels);ok(p.tool!=1026&&p.note.startsWith("多资源集中"),"three paid rewards permit a useful batch");
  m=map(cell(1,2,0,1),cell(7,2,0,0),cell(13,2,0,0),cell(19,2,0,0),cell(25,2,0,0),cell(31,2,0,0));p=MinePlanner.choose(m,labels);ok(p.tool==1028&&p.note.startsWith("困难路线"),"long unavoidable stone corridor permits a drill");m.allowTools=false;pick(m,"manual tool opt-out remains authoritative");
  m=map(cell(1,0,MinePlanner.DIAMOND,1),cell(2,1,MinePlanner.MAGIC_L,1),cell(7,1,MinePlanner.COIN_L,1),cell(8,1,MinePlanner.PICK,1));p=MinePlanner.choose(m,labels);ok(p.tool==0&&p.id==1,"free selected reward must be collected before any consumable");
  m=map(cell(1,1,MinePlanner.MAGIC_L,1),cell(2,1,MinePlanner.COIN_L,1),cell(7,1,MinePlanner.PICK,1));m.picks=0;p=MinePlanner.choose(m,labels);ok(p.index<0&&p.note.contains("镐子不足"),"empty picks must not silently switch to burning tools");
  m=map(cell(1,0,MinePlanner.PICK,1));m.picks=0;p=MinePlanner.choose(m,labels);ok(p.tool==0&&p.id==1,"free pick replenishment is still collected with no picks");
  System.out.println("0.52 tool conservation: ten ordinary-brick updates use picks only; one pickup, cheap pair, single/full/cracked/off-route stones conserve tools; paid clusters and genuinely difficult routes justify tools; free pickups, opt-out and empty-pick waiting preserved.");
 }
}
