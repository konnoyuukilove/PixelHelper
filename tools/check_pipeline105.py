from pathlib import Path
import ast,subprocess,tempfile
r=Path(__file__).resolve().parents[1]
program=ast.parse((r/'tools/check_record_control53.py').read_text())
harness=next(n.value.value for n in ast.walk(program) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='harness' for t in n.targets) and isinstance(n.value,ast.Constant))
harness=harness.replace('import java.io.*;import java.util.*;','import java.io.*;import java.util.*;import java.nio.file.*;')
harness=harness.replace('public class Control53Harness','public class Pipeline105Harness').replace('static String raw="",rawEvents62="",receiptRaw63="";','static String raw="",rawEvents62="",receiptRaw63="",full105="";')
harness=harness.replace('"\\n__EVENT_END53__\\n__RECEIPT63__\\n"+receiptRaw63','"\\n__EVENT_END53__\\n__FULL56__\\n"+full105+"\\n__EXEC62__\\n__RECEIPT63__\\n"+receiptRaw63')
start=harness.index(' public static void main(');end=harness.rindex('\n }\n}')
harness=harness[:start]+r'''
 static String read105(Path p)throws Exception{return new String(Files.readAllBytes(p),"UTF-8");}
 public static void main(String[] a)throws Exception{
  Path root=Paths.get(a[1]);Context c=new Context(new File(a[0]));
  MiningControl.demos=MineReplay.read(root.resolve("fixtures104/player-record.txt").toFile());MiningControl.demoCount=MiningControl.demos.steps.size();
  c.getSharedPreferences("floating",0).edit().putInt("mine_mode53",2).commit();
  RootOps.raw=read105(root.resolve("fixtures105/current.txt"));RootOps.full105=read105(root.resolve("fixtures105/full.txt"));
  MiningControl.step(c,2097152);
  ok(MiningControl.pendingMap63!=null&&MiningControl.pendingGrid63==1155640&&MiningControl.pendingIndex63==627&&MiningControl.pendingTool63==1028,"production controller writes actual original drill");
  boolean origin=false,current=false;for(MinePlanner.Cell tile:MiningControl.origin56.values())if(tile.id==1155639)origin=tile.ground==1&&tile.res==1;
  for(MinePlanner.Cell tile:MiningControl.world56.values())if(tile.id==1155639)current=tile.ground==0&&tile.res==0;
  ok(origin&&current,"current merging preserves independent original resource identity");
  String nonce=MiningControl.pendingMap63.nonce;RootOps.receiptRaw63=nonce+"\nSENT\n627\n1155640\n1028\n";
  int issued=RootOps.writes.size();for(int n=0;n<20;n++)MiningControl.step(c,2097152);
  ok(MiningControl.sent63&&RootOps.writes.size()==issued,"20 sent-state polls cannot rewrite a consuming plan");
  RootOps.receiptRaw63=nonce+"\nACK\n627\n1155640\n1028\n";MiningControl.step(c,2097152);
  ok(MiningControl.pendingMap63==null&&MiningControl.note.contains("等待"),"ACK before map update waits without repeating the drill");
  MineReplay.Step after=null;for(MineReplay.Step s:MiningControl.demos.steps)if(s.id.endsWith(":483"))after=s;
  MinePlanner.MapData next=MinePlanner.parse(MineReplay.snapshot(after.before));next.nonce="1796115786:12571";next.depth+=6000;next.base=192508;next.snap+=86;next.picks=95;next.lineTools=676;next.areaTools=620;
  for(MinePlanner.Cell tile:next.cells){tile.id+=36000;tile.index+=516;}
  RootOps.raw=MineReplay.snapshot(next);MiningControl.step(c,2097152);
  ok(MiningControl.pendingMap63!=null&&MiningControl.pendingGrid63==1155651&&MiningControl.pendingIndex63==638&&MiningControl.pendingTool63==1026,"fresh drill settlement resumes next original recorded pick");
  System.out.println("Pipeline105 PASS: actual controller read/merge/plan/SENT/ACK/map-update sequence; original627/1155640/drill then638/1155651/pick; 20 polls without duplicated tools.");
 }
}'''
writer=next(l for l in (r/'src/com/yuuki/egskip/RootOps.java').read_text().splitlines() if l.strip().startswith('static String refineRulesWrite76('))
harness=harness.replace('class RootOps{','class RootOps{'+writer)
with tempfile.TemporaryDirectory(prefix='pipeline105-') as d:
 folder=Path(d)
 for name in ['MiningControl','MinePlanner','MineReplay','MineRoute56']:
  text=(r/'src/com/yuuki/egskip'/(name+'.java')).read_text().replace('import android.content.*;','').replace('return System.currentTimeMillis()/1000;','return 1796115786L;')
  (folder/(name+'.java')).write_text(text)
 (folder/'Pipeline105Harness.java').write_text(harness)
 subprocess.run(['java','-jar',str(r/'toolchain/ecj.jar'),'-1.8','-proc:none','-nowarn','-d',d,*map(str,folder.glob('*.java'))],check=True)
 subprocess.run(['java','-cp',d,'com.yuuki.egskip.Pipeline105Harness',d,str(r/'tools')],check=True)
