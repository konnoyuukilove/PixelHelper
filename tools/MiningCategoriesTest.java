package com.yuuki.egskip;
import java.util.*;
public class MiningCategoriesTest {
 static MinePlanner.Cell cell(int id,int ground,int kind,int unlocked){MinePlanner.Cell c=new MinePlanner.Cell();c.id=id;c.index=id-1;c.ground=ground;c.res=kind;c.unlocked=unlocked;return c;}
 static MinePlanner.MapData map(MinePlanner.Cell...cells){MinePlanner.MapData m=new MinePlanner.MapData();m.nonce="1:1";m.picks=100;m.cells.addAll(Arrays.asList(cells));return m;}
 static void ok(boolean value,String message){if(!value)throw new AssertionError(message);}
 public static void main(String[] args){
  String[] old={"待标记","金币矿·小","金币矿·中","金币矿·大","魔石矿·小","魔石矿·中","魔石矿·大","钻石","镐子","炸药/钻头等道具","宝箱（未分级）","普通蛋","蓝蛋","金蛋","忽略"};
  for(int k=0;k<old.length;k++)ok(MinePlanner.LABELS[k].equals(old[k]),"saved category index changed "+k);
  Set<Integer> all=new HashSet<Integer>();for(int[] group:MinePlanner.CATEGORY_KINDS)for(int k:group)ok(k>0&&k<MinePlanner.LABELS.length&&all.add(k),"missing/duplicate group item");
  for(int k=1;k<MinePlanner.LABELS.length;k++)if(k!=MinePlanner.CHEST)ok(all.contains(k),"inaccessible category "+k);
  Map<Integer,Integer> labels=new HashMap<Integer,Integer>();for(int k=1;k<MinePlanner.LABELS.length;k++)labels.put(k,k);
  ok(MinePlanner.choose(map(cell(1,1,15,1),cell(2,1,3,1)),labels).id==1,"crystal priority");
  ok(MinePlanner.choose(map(cell(1,1,16,1)),labels).index<0,"potion must not be mined");
  MinePlanner.Plan blocked=MinePlanner.choose(map(cell(1,1,16,1),cell(2,1,7,0)),labels);ok(blocked.id==0&&blocked.alert,"potion must not become a tunnel");
  MinePlanner.Plan alternate=MinePlanner.choose(map(cell(1,1,16,1),cell(2,1,7,0),cell(7,1,0,1),cell(8,1,0,0)),labels);ok(alternate.id==7,"alternate path around potion");
  MinePlanner.MapData blast=map(cell(1,1,7,1),cell(2,1,15,1),cell(3,1,16,1),cell(7,1,8,1));blast.areaTools=2;blast.lineTools=2;MinePlanner.Plan p=MinePlanner.choose(blast,labels);
  if(p.tool==1028||p.tool==1029){MinePlanner.Cell center=null;for(MinePlanner.Cell c:blast.cells)if(c.id==p.id)center=c;for(MinePlanner.Cell c:blast.cells)if(c.res==16){boolean hit=p.tool==1029?Math.abs(c.row()-center.row())+Math.abs(c.col()-center.col())<3:c.index/6>=blast.snap&&c.index/6<blast.snap+6&&(c.col()==center.col()||c.index/6==blast.snap&&Math.abs(c.col()-center.col())==1);ok(!hit,"tool footprint collects potion");}}
  ok(MinePlanner.choose(map(cell(1,1,17,1),cell(2,1,18,1),cell(3,1,19,1)),labels).id==3,"three chest tiers");
  Map<Integer,Integer> priorities=new HashMap<Integer,Integer>();priorities.put(1,4);priorities.put(7,0);
  ok(MinePlanner.choose(map(cell(1,1,1,1),cell(2,1,7,1)),labels,priorities).id==1,"configured target priority");
  priorities.put(16,4);ok(MinePlanner.choose(map(cell(1,1,16,1)),labels,priorities).index>=0,"explicit potion priority is now selectable");
  priorities.put(1,0);ok(MinePlanner.choose(map(cell(595,1,1,1)),labels,priorities).id==595,"hundredth row exception");
  MinePlanner.MapData manual=map(cell(1,1,13,1),cell(2,1,7,1));ok(MinePlanner.choose(manual,labels).alert,"gold pause");manual.cells.get(0).res=0;ok(!MinePlanner.choose(manual,labels).alert&&MinePlanner.choose(manual,labels).id==2,"automatic continuation after manual capture");
  manual=map(cell(1,1,100,1));ok(MinePlanner.choose(manual,labels).alert,"unknown pause");labels.put(100,15);ok(!MinePlanner.choose(manual,labels).alert&&MinePlanner.choose(manual,labels).id==1,"resume after classification");
  System.out.println("0.50 mining categories: all grouped choices accessible, old IDs stable, crystal/three chest tiers, configurable priority and hundred-row exception, potion detours/tool exclusion, manual capture/classification continuation passed.");
 }
}
