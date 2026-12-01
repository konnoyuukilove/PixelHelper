from check_refine49 import *
# Filter must reject even SSS on an unselected stat. Existing locks are never changed.
def typed(quality=(6,6,2,1,1),types=(3,3,3,3,3),locked=()):
 page=fixture(quality,locked)
 for j,row in page[0x40041e8]['SuccinctDataDic'].items():row['AttrList']=[{'Id':types[j-1]}]
 return page
page=typed();a,s=tick(page=page);assert len(a)==1,'unwanted SSS must continue'
assert all(row['IsLock']==0 for row in page[0x40041e8]['SuccinctDataDic'].values())
for stat in [1,2]:
 page=typed((5,1,1,1,1),(stat,3,3,3,3));a,s=tick(page=page);assert not a and s[K('refine_halt49')]=='1','wanted SS stops'
 # No extra roll while paused; a direct manual game-button press sends ONE roll.
 a,s=tick(page=page,store=s);assert not a
 a,s=run(RF,rv=0x9cd5c,top=page,arg0_override41=page,store=s,now=N+1,inventory={100:1000,200:100});assert len(a)==1 and a[0][1]['HeroId']==42 and s[K('refine_wait49')]=='1'
 a,s=run(RF,rv=0x9cd5c,top=page,arg0_override41=page,store=s,now=N+1,inventory={100:1000,200:100});assert not a,'manual double tap must not double-spend'
 _,s=run(RF,rv=0x6b0e8,store=s,reply={'HeroId':42},now=N+2)
 page=typed((6,2,1,1,1),(3,3,3,3,3));a,s=tick(page=page,store=s,now=N+2);assert len(a)==1,'manual result with unwanted stats resumes auto without toggle'
# Three locked desired SS/SSS never trap a resumed session in the same pause.
a,s=tick(page=typed((5,6,5,6,1),(1,2,1,3,3),locked=(1,2,3)));assert len(a)==1
# Custom whitelist and explicit none are honored; changing settings clears the pause.
store=dict(BASE,**{PATH+'refine-grade.txt':'5\n6\n',PATH+'refine-rules76.txt':'1\n0\n0\n1\n',PATH+'refine-keep71.txt':'\n减伤\n'})
a,s=tick(page=typed(),store=store);assert not a and s[K('refine_halt49')]=='1'
s[PATH+'refine-keep71.txt']='\n';a,s=tick(page=typed(),store=s,now=N+1);assert len(a)==1
# Full dynamic catalog is exported using genuine IEnumerable -> array materialization.
assert 'C71,1,攻击' in s[PATH+'refine-values.txt'] and 'C71,3,减伤' in s[PATH+'refine-values.txt']
# Quality below threshold and all locks/material guards retain native protection.
a,s=tick(page=typed((4,1,1,1,1),(1,3,3,3,3)));assert len(a)==1
for opts in [dict(inventory={100:0,200:0}),dict(page=typed(locked=(1,2,3,4,5))),dict(top=False)]:assert not tick(**opts)[0]
# Metadata closures bind only real definitions over the actual game config type.
for key,name in [('config_token','GetJsonConfig'),('cast_token','Cast'),('array_token','ToArray')]:
 row=p.net.mdtables.MethodSpec.rows[(manifest['refine71'][key]&0xffffff)-1];assert str(row.Method.row.Name)==name and row.Instantiation.value==bytes.fromhex('0a011250')
print('Refine71 PASS: selected speed/attack SS pause, unwanted SSS ignored, manual press resumes one request, double-click/ACK guards, locked stats no pause loop, changed/empty whitelist, true attribute catalog and generic definitions; no lock mutation or automatic purchase.')
