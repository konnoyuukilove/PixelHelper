from check_daily import *

boundary=1728000000+28800
store=dict(BASE)
def update(item,before,after,now=boundary,role=42):
 global store
 _,store=run(0,rv=0x7ef7b,arg1=item,wallet_value=after,
             arg0_override41={0x4003f3c:before,0x4003f3d:before},
             now=now,role=role,store=store)

def amount(counter,day=20000,role=42):
 return int(store.get(f'egskip93_wallet_{counter} ; {role} ; {day}','0'))

update(1002,10,60,boundary-1)
update(1002,60,65)
update(1002,65,62)
update(1001,14,11)
update(1001,11,12)
update(1001,12,12)
update(1030,0,100)
update(1001,0,20,role=0)
update(1001,0,50,role=99)
assert amount('coin_in',19999)==50
assert [amount(k) for k in ['coin_in','coin_out','gem_in','gem_out']]==[5,3,1,3]
assert amount('gem_in',role=99)==50
print('PASS: observed gains/spend, duplicate, unrelated resource, account isolation and 16:00 rollover')

_, exported=run(0,now=boundary,role=42,store=store,full_prefix=True)
snapshot=next(v for k,v in exported.items() if k.endswith('/wallet-today.txt'))
lines=snapshot.splitlines()
assert lines[:5]==['20000','5','3','1','3']
assert len(lines)==35 and lines[5].split(' ; ')==['50','0','0','0']
_, exported=run(0,now=boundary,role=99,store=exported,full_prefix=True)
# Next export after the normal write interval must rebuild the account's history.
_, exported=run(0,now=boundary+6,role=99,store=exported,full_prefix=True)
snapshot=next(v for k,v in exported.items() if k.endswith('/wallet-today.txt'))
assert snapshot.splitlines()[3]=='50'
assert snapshot.splitlines()[5].split(' ; ')==['0','0','0','0']
print('PASS: history uses 30 previous game days and rebuilds on account change')
