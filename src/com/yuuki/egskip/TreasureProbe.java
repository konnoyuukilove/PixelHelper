package com.yuuki.egskip;
import java.util.concurrent.*;
/** Independent, bounded, read-only board reader. No shared control script or task queue. */
final class TreasureProbe {
 interface Source {String read() throws Exception;void close();default void disable()throws Exception{}}
 interface Listener {void result(TreasureBoard board,String error);}
 private final Source source;
 private final ScheduledExecutorService worker=Executors.newSingleThreadScheduledExecutor(r->{Thread t=new Thread(r,"treasure-probe");t.setDaemon(true);return t;});
 private ScheduledFuture<?> task;private long generation;private boolean closed;
 TreasureProbe(Source source){this.source=source;}
 synchronized void start(Listener listener){
  if(closed)return;cancelTask();final long epoch=generation;
  task=worker.scheduleWithFixedDelay(()->{
   TreasureBoard board=null;String error=null;
   try{String raw=source.read();int end=raw.indexOf("END98");
    if(end<0)throw new IllegalArgumentException("未收到棋盘。保持甜宴探宝打开；若持续无数据，请在助手首页点“首次准备 / 更新并启动游戏”。");
    board=new TreasureBoard(raw.substring(0,end+5),System.currentTimeMillis()/1000);
   }catch(Exception e){error=e.getMessage()==null?"读取失败，请检查 Root 授权":e.getMessage();}
   synchronized(TreasureProbe.this){if(closed||generation!=epoch)return;listener.result(board,error);}
  },0,250,TimeUnit.MILLISECONDS);
 }
 private void cancelTask(){generation++;if(task!=null)task.cancel(false);task=null;}
 synchronized void stop(){stop(null);}
 synchronized void stop(Listener listener){
  if(closed)return;cancelTask();final long epoch=generation;
  worker.execute(()->{String message="检测已关闭";try{source.disable();}catch(Exception e){message="读取已停止，关闭确认失败；请等待5秒并检查 Root 授权。";}
   synchronized(TreasureProbe.this){if(!closed&&generation==epoch&&listener!=null)listener.result(null,message);}
  });
 }
 synchronized void close(){if(closed)return;stop();closed=true;worker.execute(()->source.close());worker.shutdown();}
}
