from pathlib import Path
import subprocess,tempfile
p=Path(__file__).resolve().parents[1]
test=r'''package com.yuuki.egskip;
public class Pipe57Test {
 static void ok(boolean v,String s){if(!v)throw new AssertionError(s);}
 public static void main(String[] a)throws Exception{
  RootPipe57 pipe=new RootPipe57(new String[]{"/bin/sh"},2000);
  RootPipe57.Reply x=pipe.run("printf '%s' $$"),y=pipe.run("printf '%s' $$");ok(x.code==0&&x.text.equals(y.text),"reuse process, delimit output without trailing newline");
  x=pipe.run("echo issue >&2; exit 4");ok(x.code==4&&x.text.contains("issue"),"nonzero status and stderr retained");
  ok(pipe.run("echo after").text.contains("after"),"subshell exit doesn't kill session");Process original=pipe.process;pipe.close();ok(original.waitFor(1000,java.util.concurrent.TimeUnit.MILLISECONDS),"close ends process");
  RootPipe57 timed=new RootPipe57(new String[]{"/bin/sh"},120);long start=System.nanoTime();try{timed.run("sleep 1; echo too-late");throw new AssertionError("timeout");}catch(java.io.IOException expected){}ok((System.nanoTime()-start)/1000000<800,"timeout bounded, no replay");
  ok(timed.run("echo fresh").text.contains("fresh"),"new command after disconnect uses new session");timed.close();
  System.out.println("Pipe57: reused process, framed/no-newline output, stderr, nonzero status, subshell isolation, bounded timeout without resend, reconnect passed");
 }
}'''
with tempfile.TemporaryDirectory() as d:
 f=Path(d)/'Pipe57Test.java';f.write_text(test)
 subprocess.run(['java','-jar',str(p/'toolchain/ecj.jar'),'-1.8','-proc:none','-nowarn','-d',d,str(p/'src/com/yuuki/egskip/RootPipe57.java'),str(f)],check=True)
 subprocess.run(['java','-cp',d,'com.yuuki.egskip.Pipe57Test'],check=True,timeout=15)
