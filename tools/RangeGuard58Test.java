package com.yuuki.egskip;
import java.util.*;
public class RangeGuard58Test {
 static void ok(boolean v,String s){if(!v)throw new AssertionError(s);}
 static MinePlanner.Cell cell(int row,int col,int ground,int resource,int unlocked){MinePlanner.Cell c=new MinePlanner.Cell();c.id=row*6+col+1;c.index=(row-100)*6+col;c.ground=ground;c.res=resource;c.unlocked=unlocked;return c;}
 static MinePlanner.Plan guard(MinePlanner.MapData m,MinePlanner.Cell center,int tool,MinePlanner.Cell loot){m.cells.clear();m.cells.add(center);m.cells.add(loot);Map<Integer,MinePlanner.Cell> all=new HashMap<Integer,MinePlanner.Cell>();for(MinePlanner.Cell c:m.cells)all.put(c.id,c);return MineRoute56.guardRange58(m,all,center,tool);}
 public static void main(String[] args){
  MinePlanner.MapData m=new MinePlanner.MapData();m.picks=10;m.snap=98;m.depth=198;MinePlanner.Cell center=cell(198,2,1,0,1);
  ok(guard(m,center,1029,cell(199,5,0,103,1))==null,"visible hundred stone outside bomb footprint doesn't block");
  ok(guard(m,center,1029,cell(197,5,0,9003,1)).alert,"75 gold egg stops even outside bomb footprint");
  ok(guard(m,center,1028,cell(199,5,0,9003,1)).alert,"75 gold egg stops even outside drill column");
  MinePlanner.Cell stone=cell(199,2,0,103,1);MinePlanner.Plan p=guard(m,center,1029,stone);ok(p.tool==0&&p.id==stone.id&&!p.alert,"in-range hundred stone is collected rather than requiring a manual tap");
  stone.ground=2;p=guard(m,center,1028,stone);ok(p==null,"intact reward stones are harvested by the recorded tool without wasting picks");
  MinePlanner.Cell egg=cell(199,2,0,9003,1);p=guard(m,center,1028,egg);ok(p.alert&&p.note.contains("金蛋")&&p.note.contains("第100排第3列"),"real in-range pet reminder identifies exact segment tile");
  m.goldPriority58=0;ok(guard(m,center,1028,egg).alert,"75 unconditional gold stop overrides old skip-gold setting");
  m.picks=0;m.goldPriority58=5;egg.ground=1;egg.unlocked=0;p=guard(m,center,1029,egg);ok(p.alert&&p.note.contains("金蛋"),"unreachable protected loot pauses with reason instead of guessing tool");
  System.out.println("Range58: out-of-footprint ordinary resources do not block; every gold egg stops, in-range stones auto collect/normal tool harvest, exact pet location, unconditional gold policy and no-resource safety passed");
 }
}
