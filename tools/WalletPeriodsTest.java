package com.yuuki.egskip;
import java.time.Instant;

public class WalletPeriodsTest {
 public static void main(String[] args){
  // Sunday Nov 1 before rollover is October 31 in the game.
  check("2026-11-01T07:59:59Z", "本周  金币 +52", "本月  金币 +302");
  check("2026-11-01T08:00:00Z", "本周  金币 +62", "本月  金币 +2");
  check("2026-11-02T08:00:00Z", "本周  金币 +2", "本月  金币 +12");
  System.out.println("PASS: 16:00 day, week, and month rollover");
 }
 private static void check(String time,String week,String month){
  long t=Instant.parse(time).getEpochSecond();
  StringBuilder rows=new StringBuilder(""+((t-28800)/86400)+"\n2\n3\n4\n5");
  for(int day=0;day<30;day++)rows.append("\n10 ; 20 ; 30 ; 40");
  String[] result=WalletPeriods.render(rows.toString(),t);
  if(!result[1].startsWith(week+" /")||!result[2].startsWith(month+" /"))
   throw new AssertionError(java.util.Arrays.toString(result));
 }
}
