from pathlib import Path
import subprocess,tempfile
root=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory(prefix='mine-control53-') as temp:
 d=Path(temp);src=d/'src/com/yuuki/egskip';src.mkdir(parents=True)
 for n in ['MineReplay','MinePlanner','MineRoute56','MiningControl']:
  text=(root/('src/com/yuuki/egskip/'+n+'.java')).read_text().replace('import android.content.*;','').replace('return System.currentTimeMillis()/1000;', 'return 1;')
  (src/(n+'.java')).write_text(text)
 harness=r'''package com.yuuki.egskip;
import java.io.*;import java.util.*;
class Prefs{Map<String,Object> v=new HashMap<String,Object>();Map<String,?> getAll(){return v;}int getInt(String k,int def){return v.containsKey(k)?((Number)v.get(k)).intValue():def;}String getString(String k,String def){return v.containsKey(k)?(String)v.get(k):def;}Prefs putString(String k,String n){v.put(k,n);return this;}long getLong(String k,long def){return v.containsKey(k)?((Number)v.get(k)).longValue():def;}Prefs edit(){return this;}Prefs putInt(String k,int n){v.put(k,n);return this;}Prefs putLong(String k,long n){v.put(k,n);return this;}Prefs clear(){v.clear();return this;}boolean commit(){return true;}void apply(){}}
class Context{Map<String,Prefs> prefs=new HashMap<String,Prefs>();File files;Context(File f){files=f;}Prefs getSharedPreferences(String n,int mode){if(!prefs.containsKey(n))prefs.put(n,new Prefs());return prefs.get(n);}File getFilesDir(){return files;}}
class RootOps{static final String FLAGS="/game/.egskip";static String raw="",rawEvents62="",receiptRaw63="";static boolean fail;static List<String> writes=new ArrayList<String>();static List<Integer> masks=new ArrayList<Integer>();static class Result{boolean ok;String text;Result(boolean o,String t){ok=o;text=t;}}static String q(String s){return "'"+s.replace("'","'\\''")+"'";}static Result setMask(Context c,int mask,String why){masks.add(mask);return new Result(!fail,fail?"runtime mismatch":"ok");}static Result patchFeatures64(Context c,int changed,int enabled,String why){int next=(c.getSharedPreferences("floating",0).getInt("mask",0)&~changed)|(enabled&changed);Result r=setMask(c,next,why);if(r.ok)c.getSharedPreferences("floating",0).edit().putInt("mask",next).commit();return r;}static Result miningShell(Context c,String script){if(script.contains("__EVENTS53__"))return new Result(true,raw+"\n__MINE_ALERT50__\n\n__REFINE46__\n\n__GRADES46__\n\n__EVENTS53__\n"+rawEvents62+"\n__EVENT_END53__\n__RECEIPT63__\n"+receiptRaw63+"\n退出码: 0");writes.add(script);return new Result(!fail,fail?"I/O failed":"退出码: 0");}}
public class Control53Harness{
 static void ok(boolean b,String m){if(!b)throw new AssertionError(m);}
 static String map(int resource,String nonce){StringBuilder b=new StringBuilder(nonce+"\n100,1,0,50,30,20\n");for(int i=0;i<48;i++)b.append(i).append(',').append(i+1).append(",1,").append(i==10?resource:0).append(",1\n");return b+"END46\n";}
 static void freshReplay107(Context c)throws Exception{MiningControl.demos(c).confirmed107.clear();MiningControl.demos(c).verified107.clear();c.getSharedPreferences("mine_progress107",0).edit().putString("confirmed","").putString("ack-key","").putString("pending","").commit();MiningControl.mode(c,2);}
 public static void main(String[] a)throws Exception{
  Context c=new Context(new File(a[0]));String pre=map(77,"1:1");String event="E53,123:1,1026,10,11\n"+pre+"END53\n";
  ok(MiningControl.mode(c)==3,"default does not silently start recording");
  String refineOnly=MiningControl.readCommand73(c,4194304);ok(!refineOnly.contains("mine-snapshot.txt")&&!refineOnly.contains("tail -c")&&refineOnly.contains("refine-values.txt"),"refine-only avoids historical mining/event reads");
  c.getSharedPreferences("floating",0).edit().putInt("mine_mode53",2).commit();String replayOnly=MiningControl.readCommand73(c,2097152);ok(replayOnly.contains("mine-receipt63.txt")&&!replayOnly.contains("tail -c")&&!replayOnly.contains("refine-values.txt"),"replay reads ACK but no recording history or disabled refine data");
  c.getSharedPreferences("floating",0).edit().putInt("mine_mode53",1).commit();ok(MiningControl.readCommand73(c,2097152).contains("tail -c"),"manual recording retains event reader");
  Process shell73=new ProcessBuilder("/bin/sh","-c",refineOnly).redirectErrorStream(true).start();ByteArrayOutputStream printed73=new ByteArrayOutputStream();InputStream out73=shell73.getInputStream();byte[] bytes73=new byte[1024];int num73;while((num73=out73.read(bytes73))!=-1)printed73.write(bytes73,0,num73);ok(shell73.waitFor()==0&&new String(printed73.toByteArray(),"UTF-8").contains("\n__MINE_ALERT50__\n"),"real shell markers are newline delimited");
  File block=new File(MiningControl.demoFile(c)+".tmp");block.mkdir();try{MiningControl.ingest(c,"\n"+event+"\n__EVENT_END53__\n");throw new AssertionError("save fault");}catch(IOException expected){}
  ok(MiningControl.demos(c).steps.isEmpty(),"failed commit does not mutate in-memory data");ok(c.getSharedPreferences("mine_recorder53",0).getLong("offset",0)==0,"failed save does not advance cursor");block.delete();
  MiningControl.ingest(c,"\n"+event+"E53,partial\n__EVENT_END53__\n");ok(MiningControl.demoCount==1,"confirmed event saved");ok(c.getSharedPreferences("mine_recorder53",0).getLong("offset",0)==event.length(),"partial frame cursor preserved");
  long offset=c.getSharedPreferences("mine_recorder53",0).getLong("offset",0);MiningControl.ingest(c,"\n"+event+"\n__EVENT_END53__\n");ok(MiningControl.demoCount==1,"repeated event deduped");ok(c.getSharedPreferences("mine_recorder53",0).getLong("offset",0)==offset+event.length(),"cursor accounts for deduped complete frame");
  MiningControl.mode(c,1);RootOps.writes.clear();RootOps.raw=pre;MiningControl.step(c,2097152);ok(RootOps.writes.isEmpty(),"record mode never writes an automatic plan");
  freshReplay107(c);RootOps.writes.clear();MiningControl.step(c,2097152);ok(RootOps.writes.size()==1&&RootOps.writes.get(0).contains("1:1\n10\n11\n1026\n"),"replay uses taught action only");try(FileOutputStream script77=new FileOutputStream(new File(c.getFilesDir(),"planner77-script.sh"))){script77.write(RootOps.writes.get(0).getBytes("UTF-8"));}
  MiningControl.receipt63(c,"wrong\nACK\n10\n11\n1026");ok(MiningControl.demos(c).sentNonce.isEmpty(),"foreign receipt nonce cannot acknowledge plan");
  MiningControl.receipt63(c,"1:1\nACK\n10\n12\n1026");ok(MiningControl.demos(c).sentNonce.isEmpty(),"wrong target cannot acknowledge plan");
  MiningControl.receipt63(c,"1:1\nSENT\n10\n11\n1026");ok(MiningControl.sent63&&MiningControl.demos(c).sentNonce.isEmpty(),"native send alone never counts as ACK");
  RootOps.writes.clear();RootOps.raw=map(77,"1:9");MiningControl.step(c,2097152);ok(RootOps.writes.isEmpty()&&MiningControl.manualAlert.isEmpty(),"unrelated map refresh while waiting is not a failed ACK");
  MiningControl.receipt63(c,"1:1\nTIMEOUT\n10\n11\n1026");ok(MiningControl.pendingMap63==null&&MiningControl.demos(c).sentNonce.isEmpty(),"timeout clears local pending without pretending an ACK; native timeout alert still gates retry");
  MiningControl.receipt63(c,"1:1\nACK\n10\n11\n1026");ok(MiningControl.demos(c).sentNonce.equals("1:1"),"late matching ACK after timeout still requires real progress instead of permitting a duplicate tool");
  freshReplay107(c);RootOps.raw=pre;MiningControl.step(c,2097152);
  RootOps.raw=map(888,"1:2");RootOps.writes.clear();MiningControl.step(c,2097152);ok(MiningControl.mode(c)==2,"unknown map stays paused in replay");ok(MiningControl.takeAlert().isEmpty(),"transient unknown map emits no alert");MiningControl.pauseSince57-=1600;MiningControl.step(c,2097152);ok(MiningControl.manualAlert.contains("未录过")&&!MiningControl.takeAlert().isEmpty(),"persistent unknown map emits one delayed alert");ok(RootOps.writes.size()==3&&RootOps.writes.get(0).startsWith(": >")&&RootOps.writes.get(1).startsWith(": >")&&RootOps.writes.get(2).contains("mine-planner77.txt")&&RootOps.writes.get(2).contains("暂停")&&!RootOps.writes.get(2).contains("mine-plan.tmp"),"unknown map clears plan and exports pause reason, never writes an automatic action");
  RootOps.fail=true;try{freshReplay107(c);throw new AssertionError("mode failure");}catch(IOException expected){}ok(MiningControl.mode(c)==2,"failed runtime switch preserves mode");RootOps.fail=false;
  freshReplay107(c);RootOps.raw=pre;MiningControl.step(c,2097152);ok(MiningControl.demos(c).sentNonce.isEmpty(),"plan write is not a native send acknowledgement");RootOps.receiptRaw63="1:1\nACK\n10\n11\n1026\n";RootOps.raw=map(77,"1:3");MiningControl.step(c,2097152);ok(MiningControl.mode(c)==2&&MiningControl.manualAlert.isEmpty()&&MiningControl.note.contains("等待矿图更新"),"ACK before map update waits and resumes without latching a pause");RootOps.receiptRaw63="";
  MiningControl.demos=null;ok(MiningControl.demos(c).steps.size()==1,"survives helper restart");
  MiningControl.ingest(c,"\n__RESET53__\n"+event+"\n__EVENT_END53__\n");ok(c.getSharedPreferences("mine_recorder53",0).getLong("offset",0)==event.length(),"truncated native log resets cursor safely");
  String first=MiningControl.activeGroup(c),second=MiningControl.newGroup(c,"第二张地图");ok(!first.equals(second),"new map id independent");MiningControl.mode(c,1);ok(RootOps.writes.get(RootOps.writes.size()-1).contains(second+":"),"native session tied to selected group");
  String secondEvent="E53,"+second+":900:1,1026,10,11\n"+map(88,"5:1")+"END53\n";MiningControl.ingest(c,"\n"+secondEvent+"\n__EVENT_END53__\n");ok(MiningControl.demos(c).count(first)==1&&MiningControl.demos(c).count(second)==1,"continue does not mix groups");
  MiningControl.editGroup(c,second,"重命名",false,false);ok(!MiningControl.demos(c).group(second).enabled&&MiningControl.demos(c).group(second).name.equals("重命名"),"group editor persists rename and disable");
  MiningControl.editGroup(c,second,"重命名",false,true);MiningControl.ingest(c,"\n"+secondEvent.replace(":900:1",":900:2")+"\n__EVENT_END53__\n");ok(!MiningControl.demos(c).groups.containsKey(second)&&MiningControl.demos(c).count(first)==1,"delete cannot be undone by late event");
  c.getSharedPreferences("floating",0).edit().putInt("mask",0).commit();RootOps.masks.clear();MiningControl.startMode(c,1);ok(RootOps.masks.size()==2&&RootOps.masks.get(0)==0&&RootOps.masks.get(1)==2097152,"explicit start toggles native epoch off then on");ok((c.getSharedPreferences("floating",0).getInt("mask",0)&2097152)!=0,"record button enables mining without extra switch");
  freshReplay107(c);RootOps.rawEvents62=event.replace("123:1,","123:99,");int replayCount62=MiningControl.demoCount;MiningControl.step(c,2097152);ok(MiningControl.demoCount==replayCount62,"replay never grows saved demonstrations from background event backlog");RootOps.rawEvents62="";
  int fixedCount62=MiningControl.demoCount;MiningControl.mode(c,3);RootOps.writes.clear();RootOps.raw=pre;MiningControl.step(c,2097152);ok(MiningControl.demoCount==fixedCount62&&RootOps.writes.isEmpty(),"paused mode neither appends records nor sends automatic plan");
  MiningControl.editGroup(c,first,"只编辑",true,false);ok(MiningControl.mode(c)==3,"editing group pauses without implicitly recording");
  for(int prior64:new int[]{0,32,524288,32|262144|524288}){c.getSharedPreferences("floating",0).edit().putInt("mask",prior64).commit();RootOps.masks.clear();MiningControl.startMode(c,2);ok(c.getSharedPreferences("floating",0).getInt("mask",0)==(prior64|2097152),"mining/replay changes only its own bit");for(int applied64:RootOps.masks)ok((applied64&~2097152)==(prior64&~2097152),"reconnect never modifies main or daily switches");}
  MiningControl.planNote62="原录制炸药";MiningControl.execution62(System.currentTimeMillis()/1000+"\n炸药操作已发送，等待回包");ok(MiningControl.executionNote62().contains("炸药操作已发送"),"native send status displayed independently of planned action");
  MiningControl.execution62("1\n旧执行状态");ok(MiningControl.execution62.isEmpty(),"stale native status ignored");
  MiningControl.execution62("broken");ok(MiningControl.execution62.isEmpty(),"invalid native status ignored");
  long exportOffset65=c.getSharedPreferences("mine_recorder53",0).getLong("offset",0);int exportCount65=MiningControl.demoCount;MiningControl.transfer(c,false);String export65=RootOps.writes.get(RootOps.writes.size()-1);ok(export65.contains("mine-demo-events.log")&&export65.contains("tail -c 33554432")&&export65.contains("矿井原始事件.log"),"explicit export includes bounded raw recording evidence");ok(MiningControl.demoCount==exportCount65&&c.getSharedPreferences("mine_recorder53",0).getLong("offset",0)==exportOffset65,"diagnostic export changes neither records nor ingestion cursor");
  String keep76=MiningControl.refineKeep71(c);MiningControl.saveRefineRules76(c,0,4,2,false);ok(c.getSharedPreferences("floating",0).getInt("refine_ss76",0)==4&&c.getSharedPreferences("floating",0).getInt("refine_sss76",0)==2&&c.getSharedPreferences("floating",0).getInt("refine_locked76",1)==0,"pause counts persisted after write success");ok(keep76.equals(MiningControl.refineKeep71(c)),"count settings preserve attribute selection");
  int writes76=RootOps.writes.size();try{MiningControl.saveRefineRules76(c,0,0,0,false);throw new AssertionError("all quantities disabled");}catch(IllegalArgumentException expected){}ok(RootOps.writes.size()==writes76,"invalid counts cannot mutate rules");
  RootOps.fail=true;try{MiningControl.saveRefineRules76(c,0,5,0,true);throw new AssertionError("write failure");}catch(IOException expected){}RootOps.fail=false;ok(c.getSharedPreferences("floating",0).getInt("refine_ss76",0)==4,"I/O failure preserves last saved count");
  ok(MiningControl.fresh103("100:7",115)&&!MiningControl.fresh103("100:7",116)&&!MiningControl.fresh103("broken",100),"snapshot freshness boundaries");
  freshReplay107(c);RootOps.receiptRaw63="";RootOps.raw=map(77,"1:11");MiningControl.step(c,2097152);
  RootOps.raw=map(77,"9999999:12");RootOps.writes.clear();MiningControl.step(c,2097152);
  ok(MiningControl.latest==null&&MiningControl.planned.isEmpty()&&RootOps.writes.size()==1&&!RootOps.writes.get(0).contains("mine-plan.tmp"),"stale/future snapshot removes old plan without sending or resetting ACK state");
  MiningControl.step(c,2097152);ok(RootOps.writes.size()==1,"stale polling does not repeatedly truncate mailbox");
  RootOps.raw=map(77,"1:13");MiningControl.step(c,2097152);ok(!MiningControl.stale103&&MiningControl.latest!=null&&RootOps.writes.size()==2,"fresh snapshot automatically restores recorded planning");
  System.out.println("Control53: record/replay/unknown mode barrier, stable-state notification, no heuristic fallback, failed switch, save fault/cursor transaction, partial frames, deduplication, restart, log reset passed");
 }
}'''
 writer76=next(line for line in (root/'src/com/yuuki/egskip/RootOps.java').read_text().splitlines() if line.strip().startswith('static String refineRulesWrite76('))
 harness=harness.replace('class RootOps{','class RootOps{'+writer76)
 (src/'Control53Harness.java').write_text(harness)
 subprocess.run(['java','-jar',str(root/'toolchain/ecj.jar'),'-1.8','-proc:none','-nowarn','-d',str(d/'classes'),*map(str,src.glob('*.java'))],check=True)
 subprocess.run(['java','-cp',str(d/'classes'),'com.yuuki.egskip.Control53Harness',str(d)],check=True)
 # Execute the actual command generated by the production controller, checking
 # optional diagnostic failure cannot hide/alter the plan's real exit status.
 for case in ['normal','diagnostic-fails','plan-fails']:
  folder=d/case;folder.mkdir();(folder/'feature2097152').touch()
  if case=='diagnostic-fails':(folder/'mine-planner77.txt.tmp').mkdir()
  if case=='plan-fails':(folder/'mine-plan.tmp').mkdir()
  script=(d/'planner77-script.sh').read_text().replace('/game/.egskip',str(folder))
  run77=subprocess.run(['/bin/sh','-c',script],capture_output=True,text=True)
  assert (run77.returncode!=0)==(case=='plan-fails'),(case,run77.returncode,run77.stderr)
  if case!='plan-fails':assert (folder/'mine-plan.txt').read_text()=='1:1\n10\n11\n1026\n'
  if case=='normal':assert '快照=1:1' in (folder/'mine-planner77.txt').read_text()
  assert not (folder/'mine-alert.txt').exists()
 print('Planner77 command: real generated plan+diagnostic shell succeeds normally, ignores optional diagnostic failure and preserves primary plan-write failure.')

