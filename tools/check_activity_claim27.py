from check_daily import *
N=1728000000
def code(a):return int(a[0][0].rsplit('_',1)[1]) if a else None
def state(**kw):
 s=dict(BASE)
 for k,v in kw.items():s[K(k)]=str(v)
 if 'sea_id' in kw:s['egskip_activity25_detail_'+str(kw['sea_id'])]='1'
 return s
def rv(n):
 t=next(t for t in p.net.mdtables.TypeDef.rows if str(t.TypeName).startswith('Handler') and str(t.TypeName).endswith(str(n)))
 token=next(m.row_index for m in t.MethodList if str(m.row.Name)=='Run');return next(v for v,row in rows.items() if row['new_rva']==p.net.mdtables.MethodDef.rows[token-1].Rva)
# Query response selects only native-ready tasks, not claimed or incomplete rows.
s=state(pending='act_chain27',expect_id=701,sea_id=701)
_,s=run(ON,rv=rv(34236),store=s,reply={'ActyId':701,'CurScore':100,'TaskList':[{'Id':1,'State':0},{'Id':2,'State':2},{'Id':3,'State':1}],'BoxList':[]})
assert s[K('act_task27')]=='3' and s[K('phase')]=='18' and s[K('pending')]=='' and s[K('reply_bg')]=='1',s
a,s=run(ON,store=s);assert code(a)==34237 and a[0][1]['ActyId']==701 and a[0][1]['TaskId']==3
_,s=run(ON,rv=rv(34238),store=s,reply={'ActyId':701});assert s[K('phase')]=='19'
a,s=run(ON,store=s);assert code(a)==34204 and a[0][1]['ActyId']==701
# Identical still-ready rows back off, but another ready task can be claimed.
_,s=run(ON,rv=rv(34236),store=s,reply={'ActyId':701,'CurScore':100,'TaskList':[{'Id':3,'State':1},{'Id':4,'State':1}],'BoxList':[]});assert s[K('act_task27')]=='4'
# Score-box native threshold, unclaimed state, ID correlation and no paid refresh.
s=state(pending='act_chain27',expect_id=701,sea_id=701)
_,s=run(ON,rv=rv(34236),store=s,reply={'ActyId':701,'CurScore':100,'TaskList':[],'BoxList':[{'Id':1,'State':2,'TargetScore':10},{'Id':2,'State':0,'TargetScore':101},{'Id':5,'State':0,'TargetScore':100}]});assert s[K('act_box_id27')]=='5'
a,s=run(ON,store=s);assert code(a)==34239 and a[0][1]['BoxId']==5
_,s=run(ON,rv=rv(34240),store=s,reply={'ActyId':701,'BoxId':6});assert s[K('pending')]=='act_box27'
_,s=run(ON,rv=rv(34240),store=s,reply={'ActyId':701,'BoxId':5});assert s[K('pending')]==''
# Standard activity task reward uses its own free-award route and TaskStatus.
s=state(pending='act_data27',expect_id=702,sea_id=702)
_,s=run(ON,rv=rv(34205),store=s,reply={'TaskList':[{'TaskId':1,'TaskStatus':2},{'TaskId':8,'TaskStatus':1}]});assert s[K('act_task27')]=='8'
a,s=run(ON,store=s);assert code(a)==34206 and a[0][1]['ActyId']==702 and a[0][1]['TaskId']==8
_,s=run(ON,rv=rv(34207),store=s,reply={'ActyId':702,'TaskInfo':{'TaskId':9}});assert s[K('pending')]=='act_claim27'
_,s=run(ON,rv=rv(34207),store=s,reply={'ActyId':702,'TaskInfo':{'TaskId':8}});assert s[K('pending')]==''
print('V27 actual production IL: ready-only standard/chain activity tasks, native score thresholds and claimed-box exclusion, matching IDs, query after every mutation, same-ready-item backoff, no paid refresh passed. Not device verification.')
