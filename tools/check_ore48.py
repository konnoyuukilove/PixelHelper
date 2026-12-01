from check_daily import *
N=1728000000;AUTO=2097152;PATH='/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/'
VIEW=next(j+0x02000001 for j,t in enumerate(p.net.mdtables.TypeDef.rows) if str(t.TypeName)=='MineWindow')
page={'type':VIEW,0x4004662:False,0x400465e:0,0x400465a:-1,0x400464d:{'CurSnapNearestItemIndex':0},0x4004650:0}
def cell(i,g=1,res=0,unlock=1):return {'GridId':i,'GroundType':g,'ResType':res,'Unlocked':unlock}
def S(**kw):
 s=dict(BASE);s.update({K(k):str(v) for k,v in kw.items()});return s
def tick(s=None,grids=None,picks=100,now=N,mask=AUTO,top=page,epoch=True):return run(mask,store=S() if s is None else s,now=now,top=top,inventory={1026:picks},extra={'MineData':{'GridList':grids or [],'Depth':100}},epoch=epoch)
def reqs(a):return [(int(n.rsplit('_',1)[1]),m) for n,m in a if n.rsplit('_',1)[-1].isdigit()]
a,s=tick(grids=[cell(1),cell(2)]);assert not reqs(a) and 'mine-snapshot.txt' in ''.join(s)
nonce=s[K('ore_nonce49')];s[PATH+'mine-plan.txt']=nonce+'\n1\n2\n1026\n';a,s=tick(s,[cell(1),cell(2)])
assert len(reqs(a))==1 and reqs(a)[0][1]['GridId']==2 and s[K('ore_wait48')]=='1'
a,s=tick(s,[cell(1),cell(2)],now=N+1,mask=AUTO|ON);assert not reqs(a)
_,s=run(AUTO,rv=0x65d34,store=s,reply={'GridId':99,'Index':1});assert s[K('ore_ack48')]=='0'
_,s=run(AUTO,rv=0x65d34,store=s,reply={'GridId':2,'Index':1});assert s[K('ore_ack48')]=='1'
a,s=tick(s,[cell(1),cell(2,0)],now=N+2);a,s=tick(s,[cell(1),cell(2,0)],now=N+3);assert not reqs(a) and s[K('ore_nonce49')]!=nonce
# Old map plans and invalid native indices/grid identities cannot mutate.
for plan in [nonce+'\n0\n1\n1026\n',s[K('ore_nonce49')]+'\n-1\n0\n0\n',s[K('ore_nonce49')]+'\n999\n1\n1026\n',s[K('ore_nonce49')]+'\n0\n99\n1026\n',s[K('ore_nonce49')]+'\n0\n1\n9999\n']:
 ss=dict(s);ss[PATH+'mine-plan.txt']=plan;assert not reqs(tick(ss,[cell(1),cell(2,0)],now=N+4)[0])
def planned(cells,tool,picks=100):
 _,ss=tick(grids=cells,picks=picks);ss[PATH+'mine-plan.txt']=ss[K('ore_nonce49')]+'\n0\n'+str(cells[0]['GridId'])+'\n'+str(tool)+'\n';return tick(ss,cells,picks=picks)
assert reqs(planned([cell(1,0,77)],0,picks=0)[0])[0][1]['ToolId']==0
for cells in [[cell(1,0)],[cell(1,unlock=0)],[cell(1,99)]]:assert not reqs(planned(cells,1026)[0])
for opts in [dict(mask=0),dict(top=None),dict(top=dict(page,**{}))]:
 if opts.get('top')==page:opts['top']=dict(page);opts['top'][0x400465a]=0
 assert not reqs(tick(grids=[cell(1)],**opts)[0])
a,s=planned([cell(1)],1026);a,s=tick(s,[cell(1)],now=N+15);assert s[K('ore_halt48')]=='1' and not reqs(a)
# Native reward handler remains byte-for-byte unchanged.
x,b,ins,_=method(0x65d34);orig=dnfile.dnPE(str(r/'build/original.dll'));ob=read_method_body_from_bytes(orig.get_data(0x65d34,1000000));at=b.header_size+x['original_start'];assert b.raw_bytes[at:at+ob.code_size]==ob.raw_bytes[ob.header_size:ob.header_size+ob.code_size]
print('v46 native mailbox: snapshot-only first, matching nonce/action, wrong replies/stale plans/invalid indices/unknown tools, native reachability, empty picks/free pickup, opt-out/navigation/manual guards, timeout latch and native reward handler preservation passed.')

sv=next(m.Rva for j,m in enumerate(orig.net.mdtables.MethodDef.rows) if j+1==0x4f00)
REQVIEW=next(j+0x02000001 for j,t in enumerate(p.net.mdtables.TypeDef.rows) if str(t.TypeName)=='C2M_UseMineToolRequest_36605')
_,ss=run(AUTO,rv=sv,store=S(),arg0_override41={'type':REQVIEW,'GridId':8,'Index':7})
assert ss[K('ore_wait48')]=='1' and ss[K('ore_grid48')]=='8' and ss[K('ore_index48')]=='7'
_,ss=run(AUTO,rv=0x65d34,store=ss,reply={'GridId':8,'Index':7});assert ss[K('ore_ack48')]=='1'
for rv in [0x19fac4,0x19f8c0,0x12f30c]:assert run(AUTO,rv=rv,store=ss)[0]==[]
print('Manual mining send observer and native input interlocks verified; helper waits for manual reply.')
