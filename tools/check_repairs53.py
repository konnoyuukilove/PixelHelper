from check_daily import *
from check_array_types52 import verify,sig
import ctypes
N=1728000000;PATH='/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/'
def S(phase=1,**kv):
 s=dict(BASE);s.update({K('service_turn'):'1',K('worker_at'):'0',K('worker_phase'):str(phase),K('farm_ready'):str(N)})
 for k,v in kv.items():s[K(k)]=str(v)
 return s
def farm(left,small,big):
 f={0x4003b63:{'IsMyFarm':True,0x4003b59:[{'FarmlandId':6,'FarmlandState':3,'LeftSec':left}]},0x4003b71:[],0x4003b75:{0x04000569:2101,0x0400056a:2102}}
 return run(ON,store=S(),extra={'FarmData':f},inventory={2101:small,2102:big})
for t,sm,bg,want in [(249,0,1404,None),(249,1,1404,None),(1800,1,1,(2101,1)),(1801,1,1,(2101,1)),(3600,3,2,(2101,1)),(3601,3,2,(2101,1)),(7200,9,9,(2101,1)),(7200,3,0,(2101,1))]:
 a,s=farm(t,sm,bg);assert (len(a)==1 and (a[0][1]['FertilizerId'],a[0][1]['FertilizerNum'])==want) if want else not a,(t,a)
assert not farm(0,9,9)[0] and not farm(900,0,0)[0]
# Opening the native manor/ranked shop must not itself prevent the automation.
U=next(j+0x02000001 for j,t in enumerate(p.net.mdtables.TypeDef.rows) if str(t.TypeName)=='UnionShopWindow')
base={'Unlocked':1,'LeftBuyNum':2,'MaxBuyNum':2,'BuyId':88,'ItemInfo':{'Id':902},'Consume':{'Id':1002,'Num':20},'RefreshLeftSec':0}
for typ,phase,cost,left in [(4,5,{'Id':1002,'Num':20},2),(4,5,{'Id':1001,'Num':0},2),(5,7,{'Id':990,'Num':150},2),(5,7,{'Id':990,'Num':150},3)]:
 row=dict(base,LeftBuyNum=left,MaxBuyNum=left,Consume=cost);s=S(phase,town_ready=N,town_type=typ)
 a,_=run(ON,store=s,top={'type':U},extra={'GuildData':{'ShopType':typ,'ShopItemList':[row]}},inventory={cost['Id']:10000})
 assert len(a)==1 and a[0][1]['BuyNum']==left,(typ,a)
# Reentrancy never clears the outer owner's busy marker or sends a request.
s=S(scheduler_busy52=1);a,s=run(ON,store=s);assert not a and s[K('scheduler_busy52')]=='1'
# Exact 0.46 delivered binary contains the over-pop. New code has clean full-body stacks.
old=(r/'build/upgrade_fixtures/runtime_v46.bytes').read_bytes();lib=ctypes.CDLL(str(r/'build/xxtea.so'));lib.decode.argtypes=[ctypes.c_void_p,ctypes.c_size_t,ctypes.c_void_p];buf=ctypes.create_string_buffer(old,len(old));key=ctypes.create_string_buffer(b'Carryu998877123'.ljust(16,b'\0'),16);lib.decode(buf,len(old)//4,key);prev=dnfile.dnPE(data=buf.raw[:-4]);om=json.loads((r/'build/runtime_manifest_v46.json').read_text())
assert om['runtime']=='94965d95ef92a6c80e9c23e16ffc904d19cb580c3327b380258df5f140f15b78'
for rv in [0x13a340,0x14b274]:
 row=next(j+1 for j,m in enumerate(_baseline32().net.mdtables.MethodDef.rows) if m.Rva==rv) if '_baseline32' in globals() else next(j+1 for j,m in enumerate(dnfile.dnPE(str(r/'build/original.dll')).net.mdtables.MethodDef.rows) if m.Rva==rv)
 oldrow=next(x for x in om['methods'] if x['original_rva']==rv);assert verify(prev,row,oldrow['new_rva'])
 assert not verify(p,row,rows[rv]['new_rva'])
 inst,ret,args=sig(p,0x6004eef);assert not inst and len(args)==2
# Protected UI trace failures cannot prevent the original callback from executing.
s=dict(BASE);s[PATH+'trace-enabled']='';a,s=run(ON,rv=0x13a340,store=s);assert 'PeakJJCResultWindow.OnInit' in s[PATH+'last-callback.txt']
a,s=run(ON,rv=0x13a340,store=dict(BASE,**{PATH+'trace-enabled':''}),fail_write=True);assert not a
print('0.48 repairs: exact fertilizer boundaries/current 249s+1404 case; open-shop max purchases; seed quotas above two; reentrancy; delivered 0.46 over-pop reproduction and current fix; optional UI-trace fault isolation passed.')
