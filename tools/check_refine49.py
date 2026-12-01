from check_daily import *
N=1728000000;RF=4194304;PATH='/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/'
VIEW=next(j+0x02000001 for j,t in enumerate(p.net.mdtables.TypeDef.rows) if str(t.TypeName)=='HeroWindow')
def fixture(qs=(2,3,2,1,1),locked=()):
 attrs={j+1:{'AttrQuality':q,'IsLock':int(j+1 in locked),'Index':j+1,'AttrList':[{'Id':1}]} for j,q in enumerate(qs)}
 cost=[{'Id':100,'Num':10} for _ in range(6)];data={'HeroId':42,'SuccinctDataDic':attrs,'QualityColor':['']*6,'ConsumeItemList':cost,'LockConsumeItemList':[{'Id':200,'Num':3} for _ in range(6)],'IsOpenAuto':False}
 return {'type':VIEW,0x40041e8:data,0x40041ed:True,0x40041ec:False,0x40041f2:{'HeroId':42}}
def tick(page=None,store=None,mask=RF,now=N,inventory=None,top=True,epoch=True):
 page=fixture() if page is None else page
 return run(mask,rv=0x98073,top=page if top else None,arg0_override41=page,store=dict(BASE,**{PATH+"refine-grade.txt":"5\n6\n",PATH+"refine-rules76.txt":"1\n0\n0\n1\n"}) if store is None else store,now=now,inventory={100:1000,200:100} if inventory is None else inventory,epoch=epoch)
a,s=tick();assert len(a)==1 and a[0][1]['HeroId']==42 and s[K('refine_wait49')]=='1'
a,s=tick(store=s,now=N+1);assert not a
_,s=run(RF,rv=0x6b0e8,store=s,reply={'HeroId':99});assert s[K('refine_ack49')]=='0'
_,s=run(RF,rv=0x6b0e8,store=s,reply={'HeroId':42});assert s[K('refine_ack49')]=='1'
a,s=tick(page=fixture((2,3,6,1,1)),store=s,now=N+1);assert not a and s[K('refine_halt49')]=='1' and '洗练已暂停' in s[PATH+'refine-alert.txt']
# Three >=SS includes locked slots; no new roll is allowed even on first entry.
a,s=tick(page=fixture((5,5,6,1,1),locked=(1,3)));assert not a and s[K('refine_halt49')]=='1'
# Existing locked SSS does not stop; only unlocked wanted SS+ stops.
a,s=tick(page=fixture((6,2,1,1,1),locked=(1,)));assert len(a)==1
for opts in [dict(mask=0),dict(top=False),dict(inventory={100:0,200:0}),dict(page=fixture(locked=(1,2,3,4,5)))]:assert not tick(**opts)[0]
a,s=tick();a,s=tick(store=s,now=N+15);assert not a and s[K('refine_halt49')]=='1'
# Closing/toggling cannot strand the serial owner after reply or timeout.
_,s=run(0,rv=0x6b0e8,store=s,reply={'HeroId':42});_,s=run(0,store=s,now=N+16);assert s[K('serial_family47')]==''
print('Fast reroll production IL: request/reply hero matching, no second in flight, new SSS stop, three SS including locked, locked SSS preservation, OFF/page/material/all-locked guards, timeout latch and ownership cleanup passed.')

# Missing calibration cannot spend; no assumptions about SS/SSS numeric codes.
a,s=tick(store=dict(BASE));assert not a and '校准' in s[PATH+'refine-alert.txt']
# Different native grade ordering is honored by the calibrated thresholds.
ss=dict(BASE,**{PATH+'refine-grade.txt':'6\n7\n',PATH+'refine-rules76.txt':'1\n0\n0\n1\n'})
a,s=tick(page=fixture((7,1,1,1,1)),store=ss);assert not a and s[K('refine_halt49')]=='1'
print('Absent grade calibration pauses, and an alternate 6/7 grading table stops SSS correctly.')
