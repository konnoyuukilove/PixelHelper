from pathlib import Path
import tempfile,subprocess
p=Path(__file__).resolve().parents[1]
root=(p/'src/com/yuuki/egskip/RootOps.java').read_text()
body=root[root.index(' static Result shell('):root.index(' static final RootPipe57')]
body=body.replace('$(id -u)','0').replace('30000','150').replace('"su","-c","sh"','"/bin/sh"')
control='''package com.yuuki.egskip;import java.io.*;
class Context {File f;Context(String p){f=new File(p);}File getFilesDir(){return f;}}
class RootOps {static String q(String v){return "'"+v+"'";}static class Result {boolean ok;String text;Result(boolean b,String t){ok=b;text=t;}}
BODY
}
public class Control78Test {
 public static void main(String[] args)throws Exception{Context c=new Context(args[0]);
  if(!RootOps.shell(c,"echo normal").ok)throw new AssertionError("normal");
  if(RootOps.shell(c,"exit 7").ok)throw new AssertionError("exit status");
  long now=System.nanoTime();try{RootOps.shell(c,"echo once >> "+RootOps.q(args[0]+"/count")+"; sleep 2");throw new AssertionError("timeout missing");}catch(IOException expected){}
  if((System.nanoTime()-now)/1000000>1200)throw new AssertionError("worker blocked");
  if(!RootOps.shell(c,"echo recovered").ok)throw new AssertionError("reconnect");
  if(!RootOps.shell(c,"wc -l < "+RootOps.q(args[0]+"/count")).text.startsWith("1"))throw new AssertionError("operation replayed");
  System.out.println("Control78 PASS: real shell wrapper timeout/reconnect/non-replay");
 }
}'''.replace('BODY',body)
s=(p/'src/com/yuuki/egskip/MiningControl.java').read_text();body=s[s.index(' static long fullReadAt78;'):s.index(' static String plannerWrite77(')].replace('System.nanoTime()/1000000L','testTime')
poll='''package com.yuuki.egskip;
class Context {}
class RootOps {static String FLAGS="/flags";static String q(String v){return "'"+v+"'";}}
public class Poll78Test {static long testTime=1000;static int mode(Context c){return 2;}static String eventRead(Context c){return "EVENTS";}
BODY
 public static void main(String[] args){Context c=new Context();int full=0;
  for(int i=0;i<8;i++){testTime=1000+i*25;String s=readCommand73(c,2097152);if(s.contains("cat '/flags/mine-full56.txt'"))full++;if(!s.contains("cat '/flags/mine-snapshot.txt'")||!s.contains("cat '/flags/mine-receipt63.txt'"))throw new AssertionError("lost fast data");}
  if(full!=1)throw new AssertionError("full-map repeated");testTime=1200;if(!readCommand73(c,2097152).contains("cat '/flags/mine-full56.txt'"))throw new AssertionError("full-map never refreshed");
  System.out.println("Poll78 PASS: eight polls/one full-map read; fast snapshot and ACK preserved");
 }
}'''.replace('BODY',body)
for name,source in [('Control78Test',control),('Poll78Test',poll)]:
 with tempfile.TemporaryDirectory() as d:
  f=Path(d)/(name+'.java');f.write_text(source)
  files=[str(f)]+([str(p/'src/com/yuuki/egskip/RootPipe57.java')] if name=='Control78Test' else [])
  subprocess.run(['java','-jar',str(p/'toolchain/ecj.jar'),'-1.8','-proc:none','-nowarn','-d',d,*files],check=True)
  subprocess.run(['java','-cp',d,'com.yuuki.egskip.'+name,d],check=True,timeout=15)
