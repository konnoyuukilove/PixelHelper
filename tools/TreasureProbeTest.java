package com.yuuki.egskip;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
public class TreasureProbeTest {
 static String fixture(){return TreasureBoardTest.fixture().replace("\n1000\n","\n"+System.currentTimeMillis()/1000+"\n");}
 static void await(CountDownLatch l)throws Exception{if(!l.await(3,TimeUnit.SECONDS))throw new AssertionError("reader did not progress");}
 public static void main(String[] args)throws Exception{
  CountDownLatch failed=new CountDownLatch(1),valid=new CountDownLatch(2),closed=new CountDownLatch(1);
  AtomicInteger disabled=new AtomicInteger();
  AtomicInteger calls=new AtomicInteger(),active=new AtomicInteger(),maximum=new AtomicInteger();
  TreasureProbe probe=new TreasureProbe(new TreasureProbe.Source(){
   public String read(){int n=active.incrementAndGet();maximum.accumulateAndGet(n,Math::max);try{return calls.incrementAndGet()==1?"":fixture();}finally{active.decrementAndGet();}}
   public void disable(){disabled.incrementAndGet();}
   public void close(){closed.countDown();}
  });
  if(calls.get()!=0)throw new AssertionError("detection must default off");
  probe.start((b,e)->{if(b==null)failed.countDown();else valid.countDown();});
  await(failed);await(valid);probe.close();await(closed);
  if(disabled.get()==0||maximum.get()!=1||calls.get()<3)throw new AssertionError("not serial continuous polling");
  CountDownLatch entered=new CountDownLatch(1),release=new CountDownLatch(1),ended=new CountDownLatch(1);
  AtomicInteger callbacks=new AtomicInteger();
  TreasureProbe stale=new TreasureProbe(new TreasureProbe.Source(){
   public String read()throws Exception{entered.countDown();await(release);return fixture();}
   public void close(){ended.countDown();}
  });
  stale.start((b,e)->callbacks.incrementAndGet());await(entered);stale.stop();stale.close();release.countDown();await(ended);
  if(callbacks.get()!=0)throw new AssertionError("late result reached closed view");
  RootPipe57 pipe=new RootPipe57(new String[]{"sh"},150);
  long start=System.nanoTime();boolean timeout=false;
  try{pipe.run("sleep 2");}catch(java.io.IOException expected){timeout=true;}finally{pipe.close();}
  if(!timeout||TimeUnit.NANOSECONDS.toMillis(System.nanoTime()-start)>1500)throw new AssertionError("unbounded read");
  System.out.println("PASS: automatic first read, continuous refresh, empty-to-valid recovery, single flight, discarded late results, shutdown and bounded root timeout");
 }
}
