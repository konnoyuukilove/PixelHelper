from check_daily import *
import check_daily as d
N=1728000000
base_rv=next(m.row.Rva for t in d._baseline32().net.mdtables.TypeDef.rows if str(t.TypeName)=='Handler_35702' for m in t.MethodList if str(m.row.Name)=='Run')
manual_rv=d._baseline32().net.mdtables.MethodDef.rows[0x25ec-1].Rva
s=dict(BASE);s[K('service_turn')]='5';s['egskip80_guild_base_due']='0'
a,s=run(ON,store=s);assert a[0][0].endswith('35701')
assert s['egskip80_guild_base_owner']==str(N) and s[K('pending')]=='guild_base80'
_,s=run(ON,rv=manual_rv,store=s,now=N+1)
assert s['egskip80_guild_base_owner']=='0' and s[K('pending')]=='' and s[K('serial_family47')]==''
assert s['egskip80_guild_base_due']==str(N+61)
_,s=run(ON,rv=base_rv,store=s,now=N+1)
assert s[K('reply_bg')]=='0','manual overview must reach native page opening'
# Unrelated mutations/dispatch queries survive manual overview navigation.
for kind in ['guild_buy55','guild_sign27','guild_bargain27','mine_snatch','coin20_data']:
 ss=dict(BASE);ss.update({K('pending'):kind,K('serial_family47'):'guild_data27','egskip80_guild_base_owner':str(N)})
 _,out=run(ON,rv=manual_rv,store=ss)
 assert out[K('pending')]==kind and out[K('serial_family47')]=='guild_data27'
# Automatic construction sets auto27, so neither cancellation nor manual
# backoff is executed and its owned reply remains quiet.
s=dict(BASE);s[K('service_turn')]='5';s['egskip80_guild_base_due']='0';_,s=run(ON,store=s)
assert s['egskip80_guild_base_due']==str(N+300)
_,s=run(ON,rv=base_rv,store=s);assert s[K('reply_bg')]=='1'
print('GuildManual80 PASS: manual overview takes its response without closing/pinning; automatic overview quiet; only read-only pending cancelled, unrelated paid/sign/mine mutations retained')
