# V41 delegates one-key formation to the real game window.
from check_daily import *
from copy import deepcopy
N=1728000000
for formation in [[],[{'Id':0,'Pos':1}],[{'Id':1,'Pos':1,'Tier':2,'SkinId':3}]]:
 old=deepcopy(formation);s=dict(BASE)
 for k,v in dict(service_turn=2,extra_phase=9,mine_detail_ready=N,mine_target=12460004596).items():s[K(k)]=str(v)
 a,s=run(ON,store=s,formation=formation,extra={'MineCaveData':{'ConsumeEnergy':10,'SnatcherBasicInfo':None},'BossBattleData':{'BossHeroList':None}},inventory={1039:100})
 assert a==[('C2M_GetRivalBattleTeamInfoRequest_34118',{'PlayerId':12460004596,'BattleType':9})],a
 assert formation==old
 assert s['egskip_mine43_ui']=='0' and s['egskip_mine42_state']=='waiting' and s[K('pending')]=='mine_team78'
print('Native rival entry; no worker-created team; saved formation independent; no fabricated occupation.')
