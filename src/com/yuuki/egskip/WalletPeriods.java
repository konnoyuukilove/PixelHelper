package com.yuuki.egskip;

import java.math.BigInteger;
import java.text.NumberFormat;
import java.util.Calendar;
import java.util.Locale;
import java.util.TimeZone;

final class WalletPeriods {
 private static final String WAIT = "等待游戏写入新一期收支";

 static String[] render(String text,long utcSeconds){
  String[] lines=text.trim().split("\\r?\\n");
  if(lines.length<5)return new String[]{WAIT};
  try{
   long shifted=utcSeconds-28800;
   long today=shifted/86400;
   if(Long.parseLong(lines[0])!=today)return new String[]{WAIT};

   Calendar date=Calendar.getInstance(TimeZone.getTimeZone("UTC"),Locale.ROOT);
   date.setTimeInMillis(shifted*1000);
   int weekOffset=(date.get(Calendar.DAY_OF_WEEK)+5)%7;
   int monthOffset=date.get(Calendar.DAY_OF_MONTH)-1;
   BigInteger[] current=new BigInteger[4];
   for(int i=0;i<4;i++)current[i]=parse(lines[i+1]);
   BigInteger[] week=current.clone(),month=current.clone();
   for(int offset=1;offset<=Math.max(weekOffset,monthOffset);offset++){
    if(lines.length<=offset+4)break;
    String[] row=lines[offset+4].split(";",-1);
    if(row.length!=4)return new String[]{WAIT};
    for(int i=0;i<4;i++){
     BigInteger value=parse(row[i]);
     if(offset<=weekOffset)week[i]=week[i].add(value);
     if(offset<=monthOffset)month[i]=month[i].add(value);
    }
   }
   NumberFormat format=NumberFormat.getIntegerInstance(Locale.CHINA);
   return new String[]{format("今日",current,format),format("本周",week,format),format("本月",month,format)};
  }catch(NumberFormatException e){return new String[]{WAIT};}
 }

 private static BigInteger parse(String raw){
  String value=raw.trim();
  if(!value.matches("[0-9]{1,19}"))throw new NumberFormatException();
  return new BigInteger(value);
 }

 private static String format(String period,BigInteger[] totals,NumberFormat number){
  return period+"  金币 +"+number.format(totals[0])+" / −"+number.format(totals[1])
     +"\n          钻石 +"+number.format(totals[2])+" / −"+number.format(totals[3]);
 }
}
