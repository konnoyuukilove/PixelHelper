from check_daily import *
def st(phase,**kw):
 s=dict(BASE);s[K('phase')]=str(phase);s[K('cycle_at')]='0'
 for k,v in kw.items():s[K(k)]=str(v)
 return s
def test(phase,extra=None,**kw):
 actions,state=run(ON,store=st(phase,category=0,pass_index=0,common_index=0,module_index=0,entry_index=0,sea_id=100),extra=extra,**kw)
 return [int(x[0].rsplit('_',1)[1]) if '_' in x[0] else x[0] for x in actions],actions,state
shop={0x4003fa9:2,0x4003fa4:None,0x4003fa5:None,0x4003fa6:None,0x4003fa7:[],0x4003f9e:[]}
assert test(0)[0]==[35101]
assert test(1,{'MonthSignUpData':{0x4003ea1:7,0x4003ea2:6}})[0]==[35103]
assert test(1,{'MonthSignUpData':{0x4003ea1:7,0x4003ea2:7}})[0]==[32001]
for f,code in [(0x4003fe2,32003),(0x4003fe4,32005),(0x4003fe9,32007)]:
 data={0x4003fe2:[],0x4003fe4:[],0x4003fe9:[]};data[f]=[{'state':2,'id':i} for i in range(70)]+[{'state':1,'id':999}]
 assert test(3,{'TaskData':data})[0]==[code]
assert test(4)[0]==[31805]
s=dict(shop);s[0x4003fa9]=0
assert test(5,{'ShopData':s})[0]==[31815]
for f,typ in [(0x4003fa4,1),(0x4003fa5,2),(0x4003fa6,3)]:
 s=dict(shop);s[f]={'GoodsList':[{'IsFree':False,'BuyTime':0,'BuyMaxTime':1,'ItemId':77},{'IsFree':True,'BuyTime':0,'BuyMaxTime':1,'ItemId':78}],'RefreshTime':123}
 codes,acts,_=test(5,{'ShopData':s});assert codes==[31812] and acts[0][1]['Type']==typ and acts[0][1]['ItemId']==78 and acts[0][1]['IsFree']==1
 s[f]['GoodsList'][1]['BuyTime']=1;assert test(5,{'ShopData':s})[0]==[36802]
s=dict(shop);s[0x4003fa7]=[{'BuyTime':0,'BuyMaxTime':2}]
assert test(5,{'ShopData':s})[0]==[31828]
assert test(5,{'ShopData':s},card=False)[0]==[36802]
s=dict(shop);s[0x4003f9e]=[{'LeftSecond':0,'BuyMaxTime':3,'BuyTime':0,'ItemId':1},{'LeftSecond':0,'BuyMaxTime':3,'BuyTime':0,'ItemId':2}]
assert test(5,{'ShopData':s})[0]==[31807]
s[0x4003f9e][0]['BuyTime']=3;assert test(5,{'ShopData':s})[0]==[36802]
s[0x4003f9e][0]['BuyTime']=0;s[0x4003f9e][0]['LeftSecond']=1;assert test(5,{'ShopData':s})[0]==[36802]
for cat,value in enumerate([0,101,103,104]):
 acts,_=run(ON,store=st(6,category=cat));assert acts[0][1]['Type']==value
rw={'Lv':1,'NormalIsReceive':False,'SeniorIsReceive':False,'NormalRewardList':[1],'SeniorRewardList':[2]}
info={'PassId':101,'Lv':10,'IsSenior':False,'TaskGroupList':[],'RewardList':[rw]}
def pdata():return {'PassportData':{0x4003f08:[{'PassId':101}],0x4003f09:info}}
assert test(7,pdata())[0]==[36814]
rw['Lv']=11;assert test(7,pdata())[0]==[]
rw['Lv']=1;rw['NormalIsReceive']=True;assert test(7,pdata())[0]==[]
info['IsSenior']=True;assert test(7,pdata())[0]==[36814]
rw['SeniorIsReceive']=True;assert test(7,pdata())[0]==[]
info['TaskGroupList']=[{'Type':1,'TaskList':[{'TaskId':7,'TaskState':1}]},{'Type':2,'TaskList':[{'TaskId':8,'TaskState':0}]}]
assert test(7,pdata())[0]==[36812]
info['PassId']=999;assert test(7,pdata())[0]==[36804]
common={'PassId':202,'Lv':10,'IsSenior':False,'RewardList':[dict(rw,NormalIsReceive=False)]}
ex={'CommonPassData':{0x4003ab0:[{'PassId':202}],0x4003aae:common}}
assert test(9,ex)[0]==[38701]
a,_=run(ON,store=st(9,common_index=0,loaded_common=202),extra=ex);assert a[0][0].endswith('_38709')
assert test(11,ex)[0]==[38009]
act={0x4003892:[{'PrefabName':'other','TitleText':'other','ActyId':50},{'PrefabName':'item_sail','TitleText':'秘海寻宝','ActyId':100}]}
assert test(13,{'ActivityData':act})[0]==[34204]
sea={'ActyId':100,'ActyLeftSec':1728001000,'MaxBoxNum':3,'CurBoxNum':3,'CurNum':2}
assert test(14,{'ActivityData':sea})[0]==[34234]
sea['CurBoxNum']=2;assert test(14,{'ActivityData':sea})[0]==[34232]
sea['CurNum']=0;assert test(14,{'ActivityData':sea})[0]==[]
pack={'State':0,'Price':'','PackId':9};mod={'ModId':3,'LeftSec':1728001000,'PackList':[pack]};chain={0x4003a68:100,0x4003a69:1728001000,0x4003a6a:[mod]}
assert test(17,{'ChainPackData':chain})[0]==[34259]
pack['Price']='paid';assert test(17,{'ChainPackData':chain})[0]==[]
pack['Price']='';pack['State']=2;assert test(17,{'ChainPackData':chain})[0]==[]
mod['PackList']=[{'State':0,'Price':'paid','PackId':8},{'State':0,'Price':'','PackId':9}];assert test(17,{'ChainPackData':chain})[0]==[]
for rv,kind,reply,e in [(0x6882f,'month',{},0),(0x69638,'pass_open',{'Type':101},101),(0x696f0,'pass_data',{'PassportInfo':{'PassId':11}},11),(0x53ec0,'sea',{'ActyId':100},100)]:
 state=st(7,expect_id=e,expect_group=e);state[K('pending')]=kind;_,state=run(ON,rv=rv,store=state,reply=reply);assert state[K('pending')]==''
state=st(7,expect_id=11);state[K('pending')]='pass_data';_,state=run(ON,rv=0x696f0,store=state,reply={'PassportInfo':{'PassId':12}});assert state[K('pending')]=='pass_data'
for typ,clears in [(2,True),(3,False)]:
 state=st(7,expect_id=8,expect_group=101,expect_type=2);state[K('pending')]='pass_task';_,state=run(ON,rv=0x69aac,store=state,reply={'TaskId':8,'PassId':101,'TaskType':typ});assert (state[K('pending')]=='')==clears
state=st(4,recover=6);state.update({K('pending'):'shop_data',K('sent'):'1727999980'});_,state=run(ON,store=state);assert state[K('phase')]=='6' and state[K('pending')]==''
print('V16 production IL passed: sign-in, task states/full scans, free shop tiers and card claims, pass categories/IDs/task groups/level and paid entitlement, live activity IDs, sea counts/boxes, limited-pack paid predecessors, response matching and timeout progression.')
