from check_daily import *
from copy import deepcopy
N=1728000000
T=lambda name:next(0x02000001+i for i,t in enumerate(p.net.mdtables.TypeDef.rows) if str(t.TypeName)==name)
def node(i,name,active=True,children=None):return {'id83':i,'name83':name,'active':active,'nodes83':children or []}
a=node(100,'Common_red');b=node(101,'RedDot_54');c=node(102,'img_red',False);label=node(103,'Txt_label')
first=node(10,'Btn_firstCharge',children=[a,c,label]);hero=node(11,'Tog_mainUI1',children=[b]);unrelated=node(12,'Tog_mainUI2',children=[node(104,'Common_red')]);reward=node(13,'Btn_reward',children=[node(105,'Common_red')])
friend=node(14,'Tog_page2',children=[node(106,'Img_red')]);give=node(15,'Btn_get',children=[node(107,'Common_red')])
main={'type':T('MainUI'),'children83':{'Btn_firstCharge':first,'Tog_mainUI1':hero,'Tog_mainUI2':unrelated}}
fr={'type':T('FriendWindow'),'children83':{'Tog_page2':friend,'Btn_get':give}}
potion=node(16,'Btn_mainafk_cheer',children=[node(108,'RedDot_70')]);bag=node(17,'Btn_mainafk_package',children=[node(109,'Common_red')]);scene={'type':T('MainScene'),'children83':{'Btn_mainafk_cheer':potion,'Btn_mainafk_package':bag}}
ui={'MainUI':main,'FriendWindow':fr};ss=dict(BASE)
x=rows[0x8f0fc];seg=manifest['repairs83']['sweep_segment'];offset=seg['start']-x['changed_start'];span=(offset,offset+seg['length'])
# Actual emitted fragment, including Unity traversal and memory ledger. No
# config object or matching red ID is supplied for these static prefab markers.
_,ss=run(524288,store=ss,now=N,ui83=ui,scene58=scene,segment42=span)
assert not a['active'] and not b['active'] and not friend['nodes83'][0]['active']
assert not potion['nodes83'][0]['active'] and not bag['nodes83'][0]['active']
assert not c['active'] and first['active'] and hero['active'] and label['active']
assert not unrelated['nodes83'][0]['active'] and not give['nodes83'][0]['active']
# Opt-out restores only markers this helper hid, including inactive descendants.
_,ss=run(0,store=ss,now=N+2,ui83=ui,scene58=scene,segment42=span)
assert a['active'] and b['active'] and friend['nodes83'][0]['active'] and not c['active']
assert potion['nodes83'][0]['active'] and bag['nodes83'][0]['active']
assert label['active'] and unrelated['nodes83'][0]['active'] and give['nodes83'][0]['active']
print('83 static prefab PASS: emitted CIL hides all first-charge/hero/application/reward/unrelated-tab markers without configs, preserves buttons and labels, restores tracked nodes on opt-out and leaves originally inactive markers untouched')
