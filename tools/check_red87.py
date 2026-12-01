from check_static_red83 import *
from check_red83 import render,cfg
# Every config category, including unknown IDs and actionable rewards.
for ident in [0,1,9,54,70,82,254,999,99999]:
 for view,path in [('TaskWindow','Btn_reward'),('ActivityWindow','Btn_free'),('FriendWindow','Btn_get'),('Opaque','Unknown'),('CommonPassWindow','Btn_reward')]:
  assert len(render(cfg(ident,view,path))[0])==1
  assert render(cfg(ident,view,path),False)[0]==[]
# Static nodes in an unlisted reward view are hidden with their buttons intact.
mark=node(201,'Common_red');button=node(202,'Btn_free',children=[mark]);inactive=node(203,'RedDot_999',False);caption=node(204,'Txt_label')
root=node(205,'UnlistedActivityRoot',children=[button,inactive,caption])
view={'children83':{'ArbitraryRoot':root}}
u={'UnlistedActivity':view};ss=dict(BASE)
acts,ss=run(524288,store=ss,now=N,ui83=u,segment42=span)
assert not acts and not mark['active'] and button['active'] and caption['active'] and not inactive['active']
# Newly activated dots are caught on the next scheduled sweep, never on every tick.
mark['active']=True
_,ss=run(524288,store=ss,now=N+1,ui83=u,segment42=span);assert mark['active']
_,ss=run(524288,store=ss,now=N+2,ui83=u,segment42=span);assert not mark['active']
_,ss=run(0,store=ss,now=N+4,ui83=u,segment42=span)
assert mark['active'] and not inactive['active'] and caption['active'] and button['active']
print('87 PASS: ALL config and static reward markers hidden, including unknown views; buttons/reward data preserved; two-second sweep and opt-out verified')
