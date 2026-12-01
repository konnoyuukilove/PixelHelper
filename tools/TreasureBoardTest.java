package com.yuuki.egskip;
public class TreasureBoardTest {
 static String fixture(){StringBuilder s=new StringBuilder("TREASURE98\n42\n2\n1000");for(int i=0;i<30;i++)s.append("\n").append(i).append(i==29?"|0|3|1|3":"|0|0|0|0");return s+"\nEND98";}
 static void reject(String s,long now){try{new TreasureBoard(s,now);throw new AssertionError("accepted invalid snapshot");}catch(IllegalArgumentException expected){}}
 public static void main(String[] args){String f=fixture();TreasureBoard b=new TreasureBoard(f,1001);if(!b.box(29)||b.box(0)||!b.label(0).equals("未知")||!b.summary().contains("第6行 第5列")||!b.summary().contains("29个未挖格子"))throw new AssertionError();reject(f,1010);reject(f,990);reject(f.replace("29|","28|"),1001);reject(f.replace("END98",""),1001);reject(f.replace("29|0|3","30|0|3"),1001);System.out.println("PASS treasure coordinates, unknown cells, stale, future, duplicate, bounds and truncated snapshots");}
}
