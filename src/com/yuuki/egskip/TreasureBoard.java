package com.yuuki.egskip;
/** Snapshot of server supplied cells; covered zero types are unknown. */
final class TreasureBoard {
 final long activity,floor,at;
 final int[][] cells=new int[30][4];
 TreasureBoard(String raw,long now) {
  String[] lines=raw.trim().split("\n");
  if(lines.length!=35||!lines[0].equals("TREASURE98")||!lines[34].equals("END98"))throw new IllegalArgumentException("尚未读到完整棋盘，请打开甜宴探宝后刷新");
  activity=Long.parseLong(lines[1]);floor=Long.parseLong(lines[2]);at=Long.parseLong(lines[3]);
  if(activity<=0||floor<0||now-at>8||at-now>5)throw new IllegalArgumentException("棋盘已过期，请保持甜宴探宝页面打开后刷新");
  boolean[] seen=new boolean[30];
  for(int i=0;i<30;i++) {
   String[] row=lines[4+i].split("\\|");
   if(row.length!=5)throw new IllegalArgumentException("棋盘数据不完整");
   int pos=Integer.parseInt(row[0]);
   if(pos<0||pos>=30||seen[pos])throw new IllegalArgumentException("棋盘坐标无效");
   seen[pos]=true;
   for(int j=0;j<4;j++){cells[pos][j]=Integer.parseInt(row[j+1]);if(cells[pos][j]<0)throw new IllegalArgumentException("棋盘数据无效");}
  }
 }
 boolean box(int p){return cells[p][1]>0&&(cells[p][2]>0||cells[p][3]>0);}
 String label(int p){int[] c=cells[p];return box(p)?"箱"+c[2]:c[1]>0?"类"+c[1]:c[0]==0?"未知":"已挖";}
 String summary(){
  StringBuilder b=new StringBuilder("第 "+floor+" 层");int hidden=0;
  for(int i=0;i<30;i++)if(box(i))b.append("\n宝箱：第").append(i/5+1).append("行 第").append(i%5+1).append("列 · 等级").append(cells[i][2]).append(cells[i][0]==0?"（未挖）":"（已挖）");else if(cells[i][0]==0&&cells[i][1]==0)hidden++;
  if(hidden>0)b.append("\n").append(hidden).append("个未挖格子未下发内容，无法确定宝箱位置");
  return b.toString();
 }
}
