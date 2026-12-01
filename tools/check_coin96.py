from check_daily import *
def claims(rows,paid,diamonds=100):
 state=dict(BASE)
 state[K('coin20_phase')]='1'
 actions,_=run(ON|(8388608 if paid else 0),store=state,diamonds=diamonds,
               extra={'ExchangeCoinData':{'list':rows}})
 return [payload[0x06002232] for name,payload in actions if name.endswith('34803')]

paid={'id':2,'left':1,'price':20,'type':1}
free={'id':1,'left':1,'price':0,'type':1}
assert claims([paid,free],False)==[1]
assert claims([paid],False)==[]
assert claims([paid],True)==[2]
assert claims([paid],True,19)==[]
print('PASS: default free only, paid opt-in and insufficient balance')
