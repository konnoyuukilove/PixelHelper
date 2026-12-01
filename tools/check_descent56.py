from check_daily import *
import subprocess
PATH='/storage/emulated/0/Android/data/com.lightcore.endlessgradespixelsaga/files/.egskip/'
# The shared original IsMissEgg predicate is called by both manual mining and
# quick-mining warnings. The new explicit flag controls its prefix independently
# of the mining automation switch. OFF retains the native predicate body.
s=dict(BASE);s[PATH+'mine-skip-egg-warning']=''
a,_=run(0,rv=0x7ccc8,store=s);assert a==[('return',0)],a
assert run(ON,rv=0x7ccc8,store=dict(BASE))[0]==[]
x,b,_,_=method(0x7ccc8);o=dnfile.dnPE(str(r/'build/original.dll'));ob=read_method_body_from_bytes(o.get_data(0x7ccc8,1000000));at=b.header_size+x['original_start'];assert b.raw_bytes[at:at+ob.code_size]==ob.raw_bytes[ob.header_size:ob.header_size+ob.code_size]
for rv in [0x19f8c0,0x12f30c]:
 original=read_method_body_from_bytes(o.get_data(rv,1000000));assert any(i.opcode.name in ['call','callvirt'] and i.operand.value==0x06006158 for i in original.instructions)
subprocess.run(['java','-jar',str(r/'toolchain/ecj.jar'),'-1.8','-proc:none','-nowarn','-d',str(r/'build/descent56-test'),str(r/'src/com/yuuki/egskip/MinePlanner.java'),str(r/'tools/DescentRoutingTest.java')],check=True)
subprocess.run(['java','-cp',str(r/'build/descent56-test'),'com.yuuki.egskip.DescentRoutingTest'],check=True)
print('0.51 generated mining warning gate: skip flag works with automation OFF; no flag retains native predicate; manual and quick warning callers still use the common predicate. Native request/data bodies retained. Local checks only.')
