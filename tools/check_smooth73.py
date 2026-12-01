from check_refine49 import *
counts={};page=fixture((6,5,4,3,2),locked=(1,2,3,4,5));s=dict(BASE,**{PATH+'refine-grade.txt':'5\n6\n'})
for _ in range(40):
 a,s=run(RF,rv=0x98073,top=page,arg0_override41=page,store=s,now=N,inventory={100:999,200:999},io_counts73=counts);assert not a
assert counts.get(PATH+'refine-values.txt')==1,counts
_,s=run(RF,rv=0x98073,top=page,arg0_override41=page,store=s,now=N+1,inventory={100:999,200:999},io_counts73=counts);assert counts[PATH+'refine-values.txt']==2
page[0x40041e8]['SuccinctDataDic'][1]['AttrQuality']=5
_,s=run(RF,rv=0x98073,top=page,arg0_override41=page,store=s,now=N+1,inventory={100:999,200:999},io_counts73=counts);assert counts[PATH+'refine-values.txt']==3,'changed calibration must publish immediately'
# Diagnostic callbacks can alternate many times per frame: file output stays
# bounded while the in-memory callback ID still reflects the latest event.
counts={};s=dict(BASE,**{PATH+'trace-enabled':''})
for _ in range(20):
 for rv in [0x13a340,0x14b274]:_,s=run(ON,rv=rv,store=s,now=N,io_counts73=counts)
assert counts.get(PATH+'last-callback.txt')==1,counts
assert s[K('last_ui52')]==str(0x14b274)
_,s=run(ON,rv=0x13a340,store=s,now=N+1,io_counts73=counts);assert counts[PATH+'last-callback.txt']==2
print('Smooth73 PASS: 40 identical refine UI ticks -> 1 values-file write; changed result publishes immediately; 40 alternating callback diagnostics -> 1 file write; current callback identity retained. Native task evaluation is not throttled.')
