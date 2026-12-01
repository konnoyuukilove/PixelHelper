from check_latency32 import *
# Native task push makes the previously unassigned final row actionable during
# an existing 5-minute idle deadline. No whole-list query or page is needed.
tasks=[task(7,status=1),task(8)]
s=S(dispatch_due30=N+300);a,s=tick(s,tasks,count=5,top=None);assert not codes(a)
s=event(s,35810,tasks,count=5)
assert s[K('dispatch_due30')]=='0' and s[K('dispatch_at')]==str(N)
a,s=tick(s,tasks,count=5,top=None);assert codes(a)==[35804] and s[K('dispatch32_expect_id')]=='8'
assert not codes(tick(dict(s),tasks,count=5,top=None)[0])
# Quota refresh wakes at reserve+1, and still stops exactly at reserve.
for quota,expected in [(3,[]),(4,[35804])]:
 ss=S(dispatch_due30=N+300);ss=event(ss,35815,[task(9)],count=quota)
 a,ss=tick(ss,[task(9)],count=quota,top=None);assert codes(a)==expected,(quota,a)
# Background notification does not release another task or paid in-flight send.
ss=S(dispatch_due30=N+300,pending='guild_buy55');ss[K('sent')]=str(N)
ss=event(ss,35810,tasks,count=5);assert ss[K('pending')]=='guild_buy55'
assert not codes(tick(ss,tasks,count=5,top=None)[0])
ss=S(dispatch_due30=N+300,dispatch32_pending='dispatch_send',dispatch32_expect_id=8,dispatch32_sent=N)
ss=event(ss,35810,tasks,count=5);assert ss[K('dispatch32_pending')]=='dispatch_send' and ss[K('dispatch_due30')]==str(N+300)
print('DispatchWake80 PASS: task/quota push wakes final row immediately without page/list query; exact reserve, primary mutation and independent dispatch receipt isolation retained')
