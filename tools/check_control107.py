from pathlib import Path
import ast,subprocess,tempfile
r=Path(__file__).resolve().parents[1]
program=ast.parse((r/'tools/check_record_control53.py').read_text())
harness=next(n.value.value for n in ast.walk(program) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='harness' for t in n.targets) and isinstance(n.value,ast.Constant))
harness=harness.replace('import java.io.*;import java.util.*;','import java.io.*;import java.util.*;import java.nio.file.*;')
harness=harness.replace('public class Control53Harness','public class Control107Harness').replace('static String raw="",rawEvents62="",receiptRaw63="";','static String raw="",rawEvents62="",receiptRaw63="",full105="";')
harness=harness.replace('"\\n__EVENT_END53__\\n__RECEIPT63__\\n"+receiptRaw63','"\\n__EVENT_END53__\\n__FULL56__\\n"+full105+"\\n__EXEC62__\\n__RECEIPT63__\\n"+receiptRaw63')
start=harness.index(' public static void main(');end=harness.rindex('\n }\n}')
harness=harness[:start]+r'''
 static String read105(Path p)throws Exception{return new String(Files.readAllBytes(p),"UTF-8");}
 public static void main(String[] a)throws Exception{
  Path root=Paths.get(a[1]);Context c=new Context(new File(a[0]));
  MiningControl.demos=MineReplay.read(root.resolve("fixtures104/player-record.txt").toFile());MiningControl.demoCount=MiningControl.demos.steps.size();MiningControl.demos.save(MiningControl.demoFile(c));
  c.getSharedPreferences("floating",0).edit().putInt("mine_mode53",2).commit();
  RootOps.raw=read105(root.resolve("fixtures106/current.txt"));RootOps.full105=read105(root.resolve("fixtures106/full.txt"));
  MiningControl.step(c,2097152);
  ok(MiningControl.pendingMap63!=null&&MiningControl.pendingGrid63==1156040&&MiningControl.pendingIndex63==427&&MiningControl.pendingTool63==1026,"production controller writes the actual first unfinished recorded chest pick");
  String nonce=MiningControl.pendingMap63.nonce;RootOps.receiptRaw63=nonce+"\nSENT\n427\n1156040\n1026\n";
  String firstKey107=MiningControl.pendingAction107;ok(!firstKey107.isEmpty()&&!c.getSharedPreferences("mine_progress107",0).getString("pending","").isEmpty(),"write-ahead pending action saved before native send");
  int beforeRestart107=RootOps.writes.size();MiningControl.demos=null;MiningControl.clearReceipt63();MiningControl.planned="";MiningControl.step(c,2097152);
  ok(MiningControl.sent63&&MiningControl.pendingAction107.equals(firstKey107)&&RootOps.writes.size()==beforeRestart107,"restart recovers exact SENT action without writing another consuming plan");
  ok(MiningControl.demos(c).confirmed107.isEmpty(),"SENT and process restart do not count as ACK");
  int issued=RootOps.writes.size();for(int n=0;n<20;n++)MiningControl.step(c,2097152);
  ok(MiningControl.sent63&&RootOps.writes.size()==issued,"20 sent-state polls cannot rewrite a consuming plan");
  RootOps.receiptRaw63=nonce+"\nACK\n427\n1156040\n1026\n";MiningControl.step(c,2097152);
  ok(MiningControl.pendingMap63==null&&MiningControl.note.contains("等待"),"ACK before map update waits without repeating the drill");
  ok(MiningControl.demos(c).confirmed107.contains(firstKey107)&&c.getSharedPreferences("mine_progress107",0).getString("pending","x").isEmpty(),"matching ACK atomically saves cursor and clears pending journal");
  MiningControl.demos=null;MiningControl.clearReceipt63();MiningControl.planned="";MiningControl.step(c,2097152);
  ok(MiningControl.pendingMap63==null&&MiningControl.demos(c).confirmed107.contains(firstKey107)&&MiningControl.note.contains("等待"),"restart after ACK retains map-update barrier and completed action");
  MiningControl.mode(c,2);MiningControl.step(c,2097152);ok(MiningControl.demos(c).confirmed107.contains(firstKey107)&&MiningControl.pendingMap63==null,"explicit reconnect retains completed cursor and the map-update barrier");
  MinePlanner.MapData next=MinePlanner.parse(RootOps.raw);next.nonce="1796116714:12711";next.picks=50;
  for(MinePlanner.Cell tile:next.cells)if(tile.id==1156040){tile.ground=0;tile.res=0;}
  RootOps.raw=MineReplay.snapshot(next);MiningControl.step(c,2097152);
  ok(MiningControl.pendingMap63!=null&&MiningControl.pendingGrid63==1156042&&MiningControl.pendingIndex63==429&&MiningControl.pendingTool63==1029,"fresh chest settlement resumes the original useful bomb at its empty center");
  System.out.println("Control107 PASS: actual controller read/merge/plan/SENT/ACK/map-update sequence; original427/1156040/pick then429/1156042/bomb with empty center; 20 polls without duplicated tools; durable pending/SENT/ACK cursor and barrier across process restarts.");
 }
}'''
writer=next(l for l in (r/'src/com/yuuki/egskip/RootOps.java').read_text().splitlines() if l.strip().startswith('static String refineRulesWrite76('))
harness=harness.replace('class RootOps{','class RootOps{'+writer)
with tempfile.TemporaryDirectory(prefix='control107-') as d:
 folder=Path(d)
 for name in ['MiningControl','MinePlanner','MineReplay','MineRoute56']:
  text=(r/'src/com/yuuki/egskip'/(name+'.java')).read_text().replace('import android.content.*;','').replace('return System.currentTimeMillis()/1000;','return 1796116714L;')
  (folder/(name+'.java')).write_text(text)
 (folder/'Control107Harness.java').write_text(harness)
 subprocess.run(['java','-jar',str(r/'toolchain/ecj.jar'),'-1.8','-proc:none','-nowarn','-d',d,*map(str,folder.glob('*.java'))],check=True)
 subprocess.run(['java','-cp',d,'com.yuuki.egskip.Control107Harness',d,str(r/'tools')],check=True)
