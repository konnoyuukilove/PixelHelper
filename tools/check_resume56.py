from check_daily import *
N=1728000000;AUTO=2097152;PATH='/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/'
VIEW=next(j+0x02000001 for j,t in enumerate(p.net.mdtables.TypeDef.rows) if str(t.TypeName)=='MineWindow')
page={'type':VIEW,0x4004662:False,0x400465e:0,0x400465a:-1,0x400464d:{'CurSnapNearestItemIndex':2},0x4004650:100}
cells=[{'GridId':565+i,'GroundType':1,'ResType':0,'Unlocked':1} for i in range(660)]
def S(**kw):
 s=dict(BASE);s.update({K(k):str(v) for k,v in kw.items()});return s
def tick(s,tool=None):return run(AUTO,store=s,top=page,extra={'MineData':{'GridList':cells,'Depth':96}},inventory={1026:99,1028:99,1029:99})
a,s=tick(S());full=s[PATH+'mine-full56.txt'];window=s[PATH+'mine-snapshot.txt'];assert len(full.splitlines())==663 and len(window.splitlines())==87
# Timeout lock prevents sends but not a fresh observation of manual progress.
s[K('ore_halt48')]='1';old=s[PATH+'mine-snapshot.txt'];cells[14]['GroundType']=0;a,s=tick(s);assert not a and s[K('ore_halt48')]=='1' and s[PATH+'mine-snapshot.txt']!=old
# A reconnect epoch re-arms only after outstanding requests drain.
a,s=run(AUTO,store=s,top=page,epoch=False,extra={'MineData':{'GridList':cells,'Depth':96}},inventory={1026:99});assert s[K('ore_halt48')]=='0'
# Native UI permits range tools on locked or empty center tiles; picks do not.
for tool in [1028,1029]:
 cells[14]['Unlocked']=1
 ss=S();_,ss=tick(ss);ss[PATH+'mine-plan.txt']=ss[K('ore_nonce49')]+'\n14\n'+str(cells[14]['GridId'])+'\n'+str(tool)+'\n';cells[14]['Unlocked']=0
 # Republish to bind the new locked state before issuing the exact recorded plan.
 _,ss=tick(ss);ss[PATH+'mine-plan.txt']=ss[K('ore_nonce49')]+'\n14\n'+str(cells[14]['GridId'])+'\n'+str(tool)+'\n';a,ss=tick(ss);req=[x for x in a if x[0].endswith('36605')];assert len(req)==1 and req[0][1]['ToolId']==tool,(tool,a)
print('Resume56: full client segment once, bounded live window, timeout observation without resend, explicit epoch re-arm and native locked/empty range-tool centers passed')
