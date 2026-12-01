from check_daily import *
from copy import deepcopy
N=1728000000
TYPE=next(0x02000001+i for i,t in enumerate(p.net.mdtables.TypeDef.rows) if str(t.TypeName)=='C2M_SnatchTreasureRequest_37307')
msg={'type':TYPE,'RpcId':193,'PlayerId':12460004068,'OccupierId':0,'LeaderSkillId':23,'TeamList':[{'Id':11,'Pos':1,'Tier':9,'SkinId':7,'Power':9999999999,'AwakenLv':3}],'SpiritTeamList':[{'Id':901,'Pos':1,'Tier':2,'SkinId':0,'Power':0,'AwakenLv':0}]}
def audit(rv,packet=None,auto=False,fault=False,reply=None):
 s=dict(BASE);s[K('auto27')]=str(int(auto));s[K('pending')]='other_job';s[K('mine_slots')]='2'
 x=rows[rv];length=manifest['mine_audit85']['segments'][str(rv)]
 a,s=run(0,rv=rv,store=s,now=N,arg0_override41=deepcopy(packet),arg1=37308,reply=reply,fail_store42=fault,segment42=(-x['changed_start'],-x['changed_start']+length))
 assert not a and s[K('pending')]=='other_job' and s[K('mine_slots')]=='2'
 return s
for rv in [0x41214,0x41221]:
 for auto in [False,True]:
  old=deepcopy(msg);s=audit(rv,msg,auto=auto);assert msg==old
  line=s[K('log_req')];assert ('自动' if auto else '手动') in line and '12460004068' in line and 'RpcId=193' in line
  assert '11,1,9,7,9999999999,3' in line and '901,1,2,0,0,0' in line,line
  assert ('Send(message,37308)' if rv==0x41221 else 'Send(message)') in line
 # Unrelated commands are untouched; logging errors never escape to callers.
 assert not audit(rv,{'type':TYPE+1}).get(K('log_req'))
 assert not audit(rv,msg,fault=True).get(K('log_req'))
 s=audit(rv,{**msg,'TeamList':None,'SpiritTeamList':None});assert '阵容=null' in s[K('log_req')]
# A manual response is recorded even with daily OFF and no owned pending request.
s=audit(0x667cc,reply={'PlayerId':12460004068,'Success':1,'SnatchedTreasureList':[{'TreasureType':1},{'TreasureType':3}]})
assert '抢矿原始回包' in s[K('log_req')] and 'Success=1' in s[K('log_req')] and '回包列表数=2' in s[K('log_req')]
# Exact native send instructions stay intact; the added code contains no request setters.
o=dnfile.dnPE(str(r/'build/original.dll'))
for rv in [0x41214,0x41221]:
 x,b,ins,_=method(rv);old=read_method_body_from_bytes(o.get_data(rv,1000));native=old.raw_bytes[old.header_size:old.header_size+old.code_size]
 assert b.raw_bytes[b.header_size+x['original_start']:b.header_size+x['changed_start']]==native
 audit_ins=[i for i in ins.values() if i.offset<b.header_size+manifest['mine_audit85']['segments'][str(rv)]]
 assert not any(i.opcode.name=='stfld' for i in audit_ins)
 assert not any(i.opcode.name in ['call','callvirt'] and getattr(i.operand,'value',0)>>24==6 and str(p.net.mdtables.MethodDef.rows[(i.operand.value&0xffffff)-1].Name).startswith('set_') for i in audit_ins)
print('85 PASS: actual emitted API-entry audit, manual/auto and both send overloads, full-width six-field heroes/pets; native body/message/pending/slots unchanged; null/unrelated/fault guards; raw manual37308 captured with daily OFF.')
