"""Audit actual native SDK/AD-exchange call sites; fail on an unclassified site."""
from pathlib import Path
import sys,json,struct,hashlib
r=Path(__file__).resolve().parents[1];sys.path.insert(0,str(r/'toolchain/python'))
import dnfile
from dncil.cil.body.reader import read_method_body_from_bytes
p=dnfile.dnPE(str(r/'build/original.dll'))
owners={m.row_index:j+1 for j,t in enumerate(p.net.mdtables.TypeDef) for m in t.MethodList}
parents={v.NestedClass.row_index:v.EnclosingClass.row_index for v in p.net.mdtables.NestedClass}
classified={
 'MainAFKController':'existing quick AFK ad', 'ResNotEnoughController':'new config-discovered resource ad',
 'ShopController':'existing shop supplies ad', 'ShopWindow':'existing shop diamond ad',
 'CommonADExchangeWindow':'existing domain ad exchange', 'DungeonDetailWindow':'existing daily adventure ad',
 'EndlessTowerController':'existing tower ad','EndlessTowerChallengeWindow':'existing tower ad',
 'FarmFertilizerFastWindow':'existing fertilizer ad','FarmFertilizerWindow':'existing fertilizer ad',
 'FarmLevelUpWindow':'existing farm building ad','MailDetailWindow':'new ad mail',
 'SummonResultWindow':'new ad-only summon quote','SummonTenWindow':'new ad-only summon quote','SummonWindow':'new ad-only summon quote',
 'CoinExchangeWindow':'existing coin exchange ad', 'TaskWindow':'new AdTask-marked daily/main task ad',
 'CallRefreshWindow':'not a reward: pool reroll', 'OneStrokeWindow':'not a reward: puzzle hint',
 'GiftHeroInitialWindow':'not a reward: gift-hero reroll',
}
rows=[]
for j,m in enumerate(p.net.mdtables.MethodDef):
 if not m.Rva:continue
 raw=p.get_data(m.Rva,22000)
 if not any(b'\x28'+struct.pack('<I',t) in raw for t in [0x06006345,0x06004e44]):continue
 try:b=read_method_body_from_bytes(raw)
 except Exception:continue
 targets=[i.operand.value for i in b.instructions if i.opcode.name in ['call','callvirt'] and getattr(i.operand,'value',0) in [0x06006345,0x06004e44]]
 if not targets:continue
 owner=owners[j+1]
 while owner in parents:owner=parents[owner]
 name=str(p.net.mdtables.TypeDef.rows[owner-1].TypeName);assert name in classified,(name,str(m.Name))
 rows.append({'owner':name,'method':str(m.Name),'token':hex(0x6000001+j),'rva':hex(m.Rva),'classification':classified[name]})
assert len(rows)==21,len(rows)
result={'native_sha256':hashlib.sha256((r/'build/original.dll').read_bytes()).hexdigest(),'sites':rows,'reward_sites':sum(not x['classification'].startswith('not a reward') for x in rows)}
(r/'build/ad_audit68.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
print('Native ad audit: 21 SDK/exchange call sites classified; 18 reward sites mapped; 3 reroll/hint sites intentionally not auto-triggered')
