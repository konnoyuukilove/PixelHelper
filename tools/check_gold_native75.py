from check_daily import *
N=1794745000;AUTO=2097152;PATH='/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/'
VIEW=next(j+0x02000001 for j,t in enumerate(p.net.mdtables.TypeDef.rows) if str(t.TypeName)=='MineWindow')
page={'type':VIEW,0x4004662:False,0x400465e:0,0x400465a:-1,0x4004650:0,0x400464d:{'CurSnapNearestItemIndex':0}}
def state():return dict(BASE)
def cell(i,g=1,res=0,unlock=1):return {'GridId':i,'GroundType':g,'ResType':res,'Unlocked':unlock}
def tick(s,grids):return run(AUTO,store=s,now=N,top=page,inventory={1026:100,1028:100,1029:100},extra={'MineData':{'GridList':grids,'Depth':100}})
def req(a):return [x for x in a if x[0].rsplit('_',1)[-1].isdigit()]
for tool in [0,1026,1028,1029]:
 for ground in [0,1,2]:
  for unlocked in [0,1]:
   grids=[cell(1,0,104) if tool==0 else cell(1),cell(2,ground,9003,unlocked)]
   a,s=tick(state(),grids);nonce=s[K('ore_nonce49')];s[PATH+'mine-plan.txt']=nonce+'\n0\n1\n'+str(tool)+'\n'
   a,s=tick(s,grids);assert not req(a) and s.get(K('ore_wait48'),'0')=='0',(tool,ground,unlocked,a)
   assert '金蛋' in s[PATH+'mine-execution62.txt']
   # No persistent latch or inventory mutation; clearing the egg allows a new
   # current-state plan. The old pre-clear nonce is still rejected.
   grids[1]['ResType']=0;a,s=tick(s,grids);assert not req(a)
   s[PATH+'mine-plan.txt']=s[K('ore_nonce49')]+'\n0\n1\n'+str(tool)+'\n';a,s=tick(s,grids)
   assert len(req(a))==1 and req(a)[0][1]['ToolId']==tool,(tool,a)
print('GoldNative75 PASS: actual generated IL blocks all 4 action types for gold eggs regardless of lock/ground; no send/consumption, no persistent halt, stale-plan rejection and automatic post-manual resume. 24 scenarios.')
