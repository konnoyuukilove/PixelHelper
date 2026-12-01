package com.yuuki.egskip;
import java.util.*;
public class MinePlannerTest {
 static MinePlanner.Cell cell(int id,int ground,int res,int unlock){MinePlanner.Cell c=new MinePlanner.Cell();c.index=id-1;c.id=id;c.ground=ground;c.res=res;c.unlocked=unlock;return c;}
 static MinePlanner.MapData map(MinePlanner.Cell...c){MinePlanner.MapData m=new MinePlanner.MapData();m.nonce="1:1";m.picks=100;m.cells.addAll(Arrays.asList(c));return m;}
 static void ok(boolean b){if(!b)throw new AssertionError();}
 public static void main(String[] args){Map<Integer,Integer> labels=new HashMap<Integer,Integer>();for(int i=1;i<15;i++)labels.put(i,i);
  ok(MinePlanner.choose(map(cell(1,1,7,1),cell(6,1,3,1)),labels).id==1);
  ok(MinePlanner.choose(map(cell(1,1,1,1),cell(2,1,4,1)),labels).index<0);
  ok(MinePlanner.choose(map(cell(1,1,11,1),cell(2,1,12,1)),labels).index<0);
  ok(MinePlanner.choose(map(cell(1,1,13,1),cell(2,1,7,1)),labels).alert);
  ok(MinePlanner.choose(map(cell(1,1,123,1)),labels).alert);
  ok(MinePlanner.choose(map(cell(595,1,1,1),cell(596,1,4,1)),labels).id>0);
  ok(MinePlanner.choose(map(cell(1,1,0,1),cell(2,1,7,0),cell(6,2,0,1)),labels).id==1);
  ok(MinePlanner.choose(map(cell(6,0,0,1),cell(7,1,7,0)),labels).index<0); // no row wrap
  MinePlanner.MapData m=map(cell(1,1,9,1),cell(2,1,8,1),cell(3,1,7,1),cell(7,1,6,1));m.areaTools=1;ok(MinePlanner.choose(m,labels).tool==1029);
  m=map(cell(1,0,7,1));m.picks=0;ok(MinePlanner.choose(m,labels).tool==0);
  m=map(cell(1,1,8,1));m.picks=0;ok(MinePlanner.choose(m,labels).index<0);
  ok(MinePlanner.parse("1:2\n100,0,0,10,0,0\n0,1,1,7,1\nEND46\n").cells.size()==1);
  ok(!MinePlanner.choose(map(cell(1,1,0,1),cell(2,1,123,0)),labels).alert); // preloaded unknown is not a calibration blocker
  ok(MinePlanner.choose(map(cell(1,1,0,1),cell(2,1,13,0)),labels).alert); // version75 stops immediately even before approaching a locked gold egg
  m=map(cell(1,1,9,1),cell(2,1,8,1),cell(3,1,123,0),cell(7,1,6,1));m.areaTools=1;MinePlanner.Plan safe=MinePlanner.choose(m,labels);ok(safe.tool!=1029||Math.abs((safe.id-1)/6)+Math.abs((safe.id-1)%6-2)>=3); // never blast the unknown cell at row0,col2
  System.out.println("Mining planner: policy, gold/unknown stop, hundred-row exception, shortest paths, row edges, batch yield, empty picks and free pickup passed.");
 }
}
