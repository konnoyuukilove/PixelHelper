from pathlib import Path
import subprocess,tempfile
r=Path(__file__).resolve().parents[1];base=Path(tempfile.mkdtemp(prefix='status42-'));src=base/'src/com/yuuki/egskip';src.mkdir(parents=True)
(src/'ExecutionStatus.java').write_text((r/'src/com/yuuki/egskip/ExecutionStatus.java').read_text())
(src/'StatusHarness.java').write_text('''package com.yuuki.egskip;
public class StatusHarness {
 static final long N=1728000000L;
 static String state(String extra){return "now="+N+"\\nenabled=1\\npid=1234\\nmtime="+(N-2)+"\\ntime="+N+"\\nstatus=日常自动：查询庄园；普通挂机已记10次\\nmine_slots=1\\n"+extra;}
 static void has(String value,String expected){if(!value.contains(expected))throw new RuntimeException(expected+" missing in "+value);}
 public static void main(String[] a){
  has(ExecutionStatus.render("enabled=0\\nstatus=日常自动：抢矿"),"日常已停止");
  has(ExecutionStatus.render("enabled=1\\npid=\\n"),"游戏进程未启动");
  has(ExecutionStatus.render("enabled=1\\npid=5\\nnow="+N),"等待游戏心跳");
  has(ExecutionStatus.render("enabled=1\\npid=5\\nnow="+N+"\\nmtime="+(N-16)+"\\nstatus=old"),"心跳已停止 16 秒");
  has(ExecutionStatus.render("ore_enabled=1\\npid=5\\nenabled=0"),"矿井自动已开启");
  String ui=ExecutionStatus.render(state("pending=\\nmine_retry="+(N+30)+"\\nrpc42=ui"));has(ui,"上次抢矿未确认，等待复查");
  String s=ExecutionStatus.render(state("pending=mine_snatch\\nsent="+(N-8)+"\\nrpc42=waiting"));has(s,"日常运行中");has(s,"抢矿 8秒");has(s,"矿位 1/3");has(s,"尚未确认占领");has(s,"07:59:58");
  s=ExecutionStatus.render(state("pending=\\npark=mine_snatch\\npark_sent="+(N-9)+"\\nrpc42=ack"));has(s,"9秒");has(s,"RPC已返回，尚未确认占领");
  s=ExecutionStatus.render(state("pending=\\nmine_retry="+(N+30)+"\\nrpc42=error\\nrpc_detail42=抢矿RPC异常；目标=99；内容=RpcException 101: denied"));has(s,"待重试 30秒");has(s,"抢矿错误：RpcException 101: denied");
  s=ExecutionStatus.render(state("pending=\\nmine_due="+(N+120)));has(s,"持续处理 / 等待到期任务");has(s,"复查 08:02:00");
  s=ExecutionStatus.render(state("pending=god_fight\\nsent="+(N-3)));has(s,"诸神试炼 3秒");
  s=ExecutionStatus.render(state("pending=\\n"));has(s,"最近动作：查询庄园");
  s=ExecutionStatus.render(state("pending=\\ndispatch_pending=dispatch_send\\ndispatch_sent="+(N-4)));has(s,"等待回包：派遣上阵 4秒");
  s=ExecutionStatus.render(state("pending=guild_base80\\nsent="+(N-2)));has(s,"查询公会与签到 2秒");
  s=ExecutionStatus.render(state("pending=\\nserial_owner67=cat_data\\nserial_since67="+(N-102)));has(s,"当前批次：猫灵契约 · 102秒");
  System.out.println("Execution status: off, missing process/heartbeat, stale heartbeat, pending/parked receipt timing, RPC accept vs actual occupation, raw error and retry deadline, idle due time, Chinese action labels and Beijing times passed.");
 }
}''')
subprocess.run(['java','-jar',str(r/'toolchain/ecj.jar'),'-1.8','-proc:none','-nowarn','-d',str(base/'classes'),*map(str,src.glob('*.java'))],check=True)
subprocess.run(['java','-cp',str(base/'classes'),'com.yuuki.egskip.StatusHarness'],check=True)
s=(r/'src/com/yuuki/egskip/OverlayService.java').read_text();poll=s[s.index('private final Runnable statusPoll='):s.index(' private boolean exportingLogs;')]
assert 'expanded&&!busy' not in poll and 'mask&262144' not in poll and 'displayExecution(result)' in poll
assert 'compactStatus=text(compactLabel' in s and 'runtimeBadge=count' in s and 'heightPixels-Math.max(0,lp.y)' in s
assert 'followLog' not in poll
print('Overlay execution badge polls independently of scroll follow, expansion and the requested switch mask; collapsed status and bounded detail view retained. Android rendering is not device-tested.')
