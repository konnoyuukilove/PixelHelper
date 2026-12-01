from check_daily import *
N=1728000000;AUTO=2097152;PATH='/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/'
VIEW=next(j+0x02000001 for j,t in enumerate(p.net.mdtables.TypeDef.rows) if str(t.TypeName)=='MineWindow')
cells=[{'GridId':1001+j,'GroundType':1,'ResType':72 if j%2 else 73,'Unlocked':1} for j in range(12)]
page={'type':VIEW,0x4004662:False,0x400465e:0,0x400465a:-1,0x400464d:{'CurSnapNearestItemIndex':0},0x4004650:150,0x400464e:{'GridList':cells}}
def S(**kw):
 s=dict(BASE);s.update({K(k):str(v) for k,v in kw.items()});return s
def tick(s):return run(AUTO,store=s,now=N,top=page,inventory={1026:100},extra={'MineData':{'GridList':cells,'Depth':160}})
s=S();s[PATH+'mine-mark.txt']='73';a,s=tick(s);assert not a and s[K('ore_mark50')]=='73'
assert s[PATH+'mine-mark-ready.txt']=='73'
# A perfectly valid action is still blocked throughout calibration.
s[PATH+'mine-plan.txt']=s[K('ore_nonce49')]+'\n0\n1001\n1026\n';a,s=tick(s);assert not a and s[K('ore_mark50')]=='73'
# Borders bind directly to native grid resources, independently of guessed row origin.
for idx in range(12):
 a,_=run(AUTO,rv=0x12f05c,store=s,arg1=idx,arg0_override41=page);assert a==[('return',idx%2==0)],a
for idx in [-1,12,999]:assert run(AUTO,rv=0x12f05c,store=s,arg1=idx,arg0_override41=page)[0]==[('return',0)]
# Switching selected types refreshes the original grid border and leaves mining stopped.
s[PATH+'mine-mark.txt']='72';a,s=tick(s);assert not a and s[K('ore_mark50')]=='72'
assert run(AUTO,rv=0x12f05c,store=s,arg1=1,arg0_override41=page)[0]==[('return',True)]
# Input handlers cannot send during calibration; closing clears stale action first.
for rv in [0x19fac4,0x19f8c0,0x12f30c]:assert run(AUTO,rv=rv,store=s)[0]==[]
s.pop(PATH+'mine-mark.txt');s[PATH+'mine-plan.txt']='';a,s=tick(s);assert not a and s[K('ore_mark50')]=='0' and s[PATH+'mine-mark-ready.txt']=='0'
# OFF and no marker fall through to the byte-preserved original selector.
assert run(0,rv=0x12f05c,store=S(ore_mark50=73),arg1=0,arg0_override41=page)[0]==[]
assert run(AUTO,rv=0x12f05c,store=S(),arg1=0,arg0_override41=page)[0]==[]
assert '屏内第' not in (r/'src/com/yuuki/egskip/OverlayService.java').read_text()
assert 'mine_labels46' not in (r/'src/com/yuuki/egskip/MiningControl.java').read_text()
assert 'mine_labels47' in (r/'src/com/yuuki/egskip/MiningControl.java').read_text()
x,b,_,_=method(0x12f05c);baseline=dnfile.dnPE(str(r/'build/original.dll'));ob=read_method_body_from_bytes(baseline.get_data(0x12f05c,1000000));at=b.header_size+x['original_start'];assert b.raw_bytes[at:at+ob.code_size]==ob.raw_bytes[ob.header_size:ob.header_size+ob.code_size]
print('Native calibration: resource-ID border binding, multiple native rows, valid-plan exclusion, next-type refresh, invalid indices, manual input interlocks, close/clear, OFF/native fallthrough, original selector preservation and legacy label isolation passed.')
