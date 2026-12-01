from check_daily import *
N=1728000000;DAY=20261112
VIEW=next(j+0x02000001 for j,t in enumerate(p.net.mdtables.TypeDef.rows) if str(t.TypeName)=='UnionBargainWindow')
def rv(n):
 t=next(t for t in p.net.mdtables.TypeDef.rows if str(t.TypeName)=='Handler_'+str(n));return next(x['original_rva'] for x in manifest['methods'] if x['new_rva']==next(m.row.Rva for m in t.MethodList if str(m.row.Name)=='Run'))
def codes(a):return [int(n.rsplit('_',1)[1]) for n,_ in a if n.rsplit('_',1)[-1].isdigit()]
def S(**kw):
 s=dict(BASE);s.update({K('service_turn'):'5',K('guild_schema55'):'1',K('guild_ready27'):str(N),K('guild_due27'):'0',K('farm20_due'):str(N+600)})
 for k,v in kw.items():s[K(k)]=str(v)
 return s
def data(**kw):
 d={'Bargained':1,'Bought':0,'ConsumeItemId':1001,'CurPrice':-20,'OriginalPrice':500,'CurDay':DAY,'BargainRefreshLeftSec':N+15000,'ItemList':[{'Id':40011,'Num':2}]};d.update(kw);return d
def tick(s=None,d=None,now=N,mask=ON,top=None):
 s=S() if s is None else s
 for k in ['afk_check','friend_check','quick_check','manor_check46']:s[K(k)]=str(now)
 s[K('farm20_due')]=str(now+600)
 return run(mask,store=s,now=now,top=top,extra={'GuildData':{'PlayerGuild':{'ShowSignIn':0}},'GuildBargainData':data() if d is None else d})
a,s=tick();assert codes(a)==[35767] and a[0][1]['CurDay']==DAY and a[0][1]['CurPrice']==-20,a
assert s[K('pending')]=='guild_buy55' and s[K('serial_family47')]=='guild_data27'
a,s=tick(s,now=N+1);assert not a
# Wrong kind never releases an active purchase, even though it invalidates the market cache.
_,s=run(ON,rv=rv(35766),store=s,now=N+1);assert s[K('pending')]=='guild_buy55'
_,s=run(ON,rv=rv(35768),store=s,now=N+2);assert s[K('pending')]=='' and s[K('guild_bought_day55')]==str(DAY)
a,s=tick(s,now=N+2);assert codes(a)==[35763],a
_,s=run(ON,rv=rv(35764),store=s,now=N+3,reply={'Bought':1,'Bargained':1})
a,s=tick(s,data(Bought=1),N+3);assert 35767 not in codes(a) and s[K('guild_due27')]==str(N+15000)
# A matched purchase receipt blocks another buy for the same day even if a stale snapshot says Bought=0.
ss=S(guild_bought_day55=DAY);a,ss=tick(ss);assert not a
# Exact signed-price boundaries: only diamond price < 0 is authorized.
for price in [-2147483648,-20,-1]:
 a,_=tick(d=data(CurPrice=price));assert codes(a)==[35767] and a[0][1]['CurPrice']==price,(price,a)
for opts in [dict(CurPrice=0),dict(CurPrice=1),dict(CurPrice=500),dict(ConsumeItemId=1002),dict(ConsumeItemId=0),dict(Bought=1),dict(CurDay=0),dict(ItemList=[]),dict(ItemList=None),dict(BargainRefreshLeftSec=N),dict(BargainRefreshLeftSec=N-1)]:
 a,_=tick(d=data(**opts));assert 35767 not in codes(a),(opts,a)
# The screenshot's market window is allowed: existing native data, no UI navigation needed.
a,_=tick(top={'type':VIEW});assert codes(a)==[35767]
# An old done-today marker (personal bargaining) must not skip the negative-price purchase.
ss=S();ss[K('done30_guild_bargain')+' ; 42']=str(N+3600);a,_=tick(ss);assert codes(a)==[35767]
# Bargain once, then get fresh server state before deciding the buy.
a,s=tick(d=data(CurPrice=100,Bargained=0));assert codes(a)==[35765]
_,s=run(ON,rv=rv(35766),store=s,now=N+1);a,s=tick(s,data(),N+1);assert codes(a)==[35763]
_,s=run(ON,rv=rv(35764),store=s,now=N+2);a,s=tick(s,data(),N+2);assert codes(a)==[35767]
# Waiting for others to lower price does not keep querying or occupy the task lane.
a,s=tick(d=data(CurPrice=100));assert not a and s[K('guild_due27')]==str(N+300) and not s.get(K('serial_family47'))
ss=dict(s);ss[K('service_turn')]='5';a,_=tick(ss,data(CurPrice=-20),N+1);assert 35767 not in codes(a)
# Expired/stale cache queries first; timeouts never directly replay an old mutation.
a,_=tick(S(guild_ready27=N-16));assert codes(a)==[35763]
a,s=tick();a,s=tick(s,now=N+15);assert 35767 not in codes(a)
s[K('service_turn')]='5';a,s=tick(s,now=N+60);assert 35763 not in codes(a),a
s[K('service_turn')]='5';a,s=tick(s,now=N+75);assert codes(a)==[35763],a
# Manual fresh data invalidates the five-minute wait without clearing unrelated ownership.
ss=S(pending='farm_data',sent=N,serial_family47='farm_data',guild_due27=N+300);_,ss=run(ON,rv=rv(35764),store=ss,now=N+1);assert ss[K('pending')]=='farm_data' and ss[K('guild_due27')]=='0'
assert 35767 not in codes(tick(mask=0)[0])
# Native success still writes Bought=1 and emits its UI notification, byte-for-byte.
x,b,_,_=method(rv(35768));old=dnfile.dnPE(str(r/'build/original.dll'));ob=read_method_body_from_bytes(old.get_data(rv(35768),100000));at=b.header_size+x['original_start'];assert b.raw_bytes[at:at+ob.code_size]==ob.raw_bytes[ob.header_size:ob.header_size+ob.code_size]
print('Bargain55: screenshot -20, strict signed negative/diamond gates, 0/positive/other currency rejection, bought/day/expiry/items/freshness, open market, old daily marker, bargain-query-buy chain, one request/ACK/requery, five-minute waiting, timeout query-first, unrelated response isolation, native receipt/UI preservation passed')
