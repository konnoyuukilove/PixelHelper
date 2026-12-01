from check_refine49 import *
# Use the generated native evaluator, not a mirrored Python decision function.
# Old attribute-only regression above remains explicit; these cases use the
# actual new default or an actual on-disk four-field rule.
def page76(qs=(1,1,1,1,1),locked=(),types=(3,3,3,3,3)):
 page=fixture(qs,locked)
 for j,row in page[0x40041e8]['SuccinctDataDic'].items():row['AttrList']=[{'Id':types[j-1]}]
 return page
def S76(rule=None,grade='5\n6\n'):
 s=dict(BASE,**{PATH+'refine-grade.txt':grade})
 if rule is not None:s[PATH+'refine-rules76.txt']=rule
 return s
def r76(page,rule=None,store=None,now=N):return tick(page=page,store=S76(rule) if store is None else store,now=now)
cases=0
for threshold in range(1,6):
 for count in range(6):
  a,s=r76(page76(tuple([5]*count+[1]*(5-count))),f'0\n{threshold}\n0\n1\n')
  assert (not a)==(count>=threshold),(threshold,count,a)
  assert int(s[K('refine_count49')])==count
  cases+=1
for threshold in range(1,6):
 for count in range(6):
  a,s=r76(page76(tuple([6]*count+[5]*(5-count))),f'0\n0\n{threshold}\n1\n')
  assert (not a)==(count>=threshold),(threshold,count,a)
  assert int(s[K('refine_sss_count76')])==count
  cases+=1
for ss in range(6):
 for sss in range(6-ss):
  a,s=r76(page76(tuple([5]*ss+[6]*sss+[1]*(5-ss-sss))))
  assert (not a)==(ss+sss>=3),'missing config defaults to 3 SS+, includes SSS'
  cases+=1
# Either count condition may stop; undesired stat names still count in quantity mode.
for qualities,stop in [((5,5,5,1,1),True),((6,6,1,1,1),True),((5,6,1,1,1),False)]:
 a,s=r76(page76(qualities),'0\n3\n2\n1\n');assert (not a)==stop;cases+=1
# Explicit lock scope, mixed existing/new rolls, and all-locked material protection.
for include in [0,1]:
 a,s=r76(page76((5,6,5,1,1),locked=(1,2)),f'0\n3\n0\n{include}\n')
 assert (not a)==bool(include) and s[K('refine_count49')]==str(3 if include else 1)
 cases+=1
# Each mode is independent. Quantity-only must not pause for a single desired SS.
for mode,quality,types,stop in [
 (0,(5,1,1,1,1),(1,3,3,3,3),False),
 (1,(5,1,1,1,1),(1,3,3,3,3),True),
 (1,(6,6,6,1,1),(3,3,3,3,3),False),
 (2,(5,1,1,1,1),(1,3,3,3,3),True),
 (2,(6,6,6,1,1),(3,3,3,3,3),True)]:
 a,s=r76(page76(quality,types=types),f'{mode}\n3\n0\n1\n');assert (not a)==stop,(mode,a);cases+=1
# Changing count settings re-evaluates before any send; unchanged pause stays latched.
page=page76((5,5,5,1,1));a,s=r76(page);assert not a and '条数' in s[PATH+'refine-alert.txt']
a,s=r76(page,store=s);assert not a
s[PATH+'refine-rules76.txt']='0\n4\n0\n1\n';a,s=r76(page,store=s,now=N+1);assert len(a)==1 and s[K('refine_wait49')]=='1'
# Manual press resumes exactly one roll even if locked SS already satisfy counts.
page=page76((5,6,5,1,1),locked=(1,2,3));a,s=r76(page);assert not a
original_locks=[v['IsLock'] for v in page[0x40041e8]['SuccinctDataDic'].values()]
a,s=run(RF,rv=0x9cd5c,top=page,arg0_override41=page,store=s,now=N+1,inventory={100:1000,200:100});assert len(a)==1
assert original_locks==[v['IsLock'] for v in page[0x40041e8]['SuccinctDataDic'].values()]
a,s=run(RF,rv=0x9cd5c,top=page,arg0_override41=page,store=s,now=N+1,inventory={100:1000,200:100});assert not a
_,s=run(RF,rv=0x6b0e8,store=s,reply={'HeroId':42},now=N+2)
page[0x40041ec]=False;a,s=r76(page,store=s,now=N+2);assert not a and s[K('refine_halt49')]=='1','still meets quantity -> pause again'
# Invalid numeric/truncated settings never roll; missing grade calibration still blocks.
for rule in ['0\n0\n0\n1\n','0\n6\n0\n1\n','3\n3\n0\n1\n','0\n3\n','0\n3\n0\n2\n']:
 a,s=r76(page76(),rule);assert not a and '暂停条件' in s[PATH+'refine-alert.txt'];cases+=1
for grade,qs in [('6\n7\n',(6,7,6,1,1)),('5\n6\n',(5,6,5,1,1))]:
 a,s=r76(page76(qs),store=S76(grade=grade));assert not a;cases+=1
print(f'Refine76 PASS: {cases} count/quality/mode/lock/config scenarios plus change-while-paused, manual single-roll/ACK/double-click and unchanged locks. SS+ includes SSS, default3, independent SSS count, OR combination, attribute-only retained. Generated CLR simulation; not phone UI testing.')
