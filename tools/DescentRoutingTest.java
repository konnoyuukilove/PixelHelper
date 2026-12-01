package com.yuuki.egskip;
import java.util.*;
public class DescentRoutingTest {
 static Map<Integer,Integer> labels=new HashMap<Integer,Integer>();
 static MinePlanner.Cell cell(int id,int ground,int res,int unlock){MinePlanner.Cell c=new MinePlanner.Cell();c.id=id;c.index=id-1;c.ground=ground;c.res=res;c.unlocked=unlock;return c;}
 static MinePlanner.MapData map(MinePlanner.Cell...cells){MinePlanner.MapData m=new MinePlanner.MapData();m.nonce="1:1";m.picks=100;m.fastDescent=true;m.cells.addAll(Arrays.asList(cells));return m;}
 static void ok(boolean b,String msg){if(!b)throw new AssertionError(msg);}
 public static void main(String[] args){for(int k=1;k<MinePlanner.LABELS.length;k++)labels.put(k,k);
  ok(MinePlanner.cost(cell(1,1,0,1),labels)==1,"normal brick costs one pick");
  ok(MinePlanner.cost(cell(1,2,0,1),labels)==2,"intact stone brick costs two");
  ok(MinePlanner.cost(cell(1,2,MinePlanner.CRACKED,1),labels)==1,"cracked stone only one remaining hit");
  ok(MinePlanner.cost(cell(1,0,MinePlanner.CRACKED,1),labels)==1,"crack icon is terrain, never free loot");
  // Equal-depth routes: two full stone hits versus a one-hit brick detour.
  MinePlanner.MapData m=map(cell(1,0,0,1),cell(7,2,0,1),cell(13,1,0,0),cell(2,1,0,1),cell(8,1,0,0),cell(14,1,0,0));
  MinePlanner.Plan p=MinePlanner.choose(m,labels);ok(p.id==7,"two-hit direct route is cheaper than three-hit detour");
  m.cells.get(1).res=MinePlanner.CRACKED;p=MinePlanner.choose(m,labels);ok(p.id==7&&p.note.contains("成本1"),"after first hit the next downward opening costs one pick");
  m=map(cell(1,0,0,1),cell(7,2,0,1),cell(13,2,0,0),cell(2,1,0,1),cell(8,1,0,0),cell(14,1,0,0));p=MinePlanner.choose(m,labels);ok(p.id==2,"three normal bricks beat four stone hits");
  // Descent wins over a nearby optional chest, but requested must-take tools win.
  m=map(cell(1,0,0,1),cell(2,1,MinePlanner.CHEST_S,1),cell(7,1,0,1),cell(13,1,0,0));p=MinePlanner.choose(m,labels);ok(p.id==7,"push down instead of chasing optional chest");
  m.cells.get(1).res=MinePlanner.TOOL;p=MinePlanner.choose(m,labels);ok(p.id==2,"collect mining tools before descent");
  // A drill can advance through plain stone even without two loot targets.
  m=map(cell(1,2,0,1),cell(7,2,0,0),cell(13,2,0,0),cell(19,2,0,0),cell(25,2,0,0),cell(31,2,0,0));m.lineTools=3;p=MinePlanner.choose(m,labels);ok(p.tool==1028,"drill accelerates downward stone corridor");
  m.allowTools=false;p=MinePlanner.choose(m,labels);ok(p.tool==1026,"tool toggle respected");
  // Potion and ordinary/blue egg settings stay editable; version75 gold is fixed-stop.
  for(int kind:new int[]{MinePlanner.POTION,MinePlanner.EGG,MinePlanner.BLUE,MinePlanner.GOLD,MinePlanner.IGNORE}){
   if(kind==MinePlanner.GOLD){ok(!MinePlanner.priorityEditable(kind),"gold fixed pause UI");for(int level:new int[]{0,4,5}){Map<Integer,Integer> pref=new HashMap<Integer,Integer>();pref.put(kind,level);p=MinePlanner.choose(map(cell(1,0,kind,1)),labels,pref);ok(p.alert&&p.index<0,"gold always pauses for old preference "+level);}continue;}
   ok(MinePlanner.priorityEditable(kind),"editable resource "+kind);Map<Integer,Integer> pref=new HashMap<Integer,Integer>();pref.put(kind,4);p=MinePlanner.choose(map(cell(1,0,kind,1)),labels,pref);ok(!p.alert&&p.id==1&&p.tool==0,"selected resource collects "+kind);
   pref.put(kind,5);p=MinePlanner.choose(map(cell(1,0,kind,1)),labels,pref);ok(p.alert&&p.index<0,"selected resource alerts "+kind);
   pref.put(kind,0);p=MinePlanner.choose(map(cell(1,0,kind,1)),labels,pref);ok(!p.alert&&p.index<0,"selected resource skips "+kind);
  }
  m=map(cell(1,1,MinePlanner.ENHANCE,1));ok(MinePlanner.choose(m,labels).id==1,"enhancement stone is an explicit target");
  m=map(cell(1,0,MinePlanner.CRACKED,1));p=MinePlanner.choose(m,labels);ok(p.id==1&&p.tool==1026,"cracked terrain is dug with one pick, not picked up as loot");
  m=map(cell(595,1,MinePlanner.COIN_S,1),cell(601,1,0,1));ok(MinePlanner.choose(m,labels).id==595,"hundred-row mineral row still collected before descent");
  ArrayList<MinePlanner.Cell> checkpoint=new ArrayList<MinePlanner.Cell>();for(int id=595;id<=600;id++)checkpoint.add(cell(id,1,MinePlanner.MAGIC_S,1));for(int id=601;id<=625;id+=6)checkpoint.add(cell(id,1,0,0));m=map(checkpoint.toArray(new MinePlanner.Cell[0]));m.depth=99;m.snap=99;m.lineTools=3;m.areaTools=3;p=MinePlanner.choose(m,labels);ok(p.tool!=1028,"do not drill past a partially uncollected hundred-row mineral line");
  System.out.println("0.51 descent routing: 1/2/remaining-1 costs, detour comparison, tool-assisted descent without loot, tool toggle, enhancement stone, configurable potion/ordinary-blue eggs plus fixed gold pause and hundred-row collection passed.");
 }
}
