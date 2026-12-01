# Read price and currency after the worker has rejected a missing Consume object.
def shop_cost48(a,cost):
 q='shop_cost48_'+str(len(a.code));save14(a,'shop_price48',b'\x16');save14(a,'shop_currency48',b'\x16')
 a.add(cost);a.jump(0x39,q);save14(a,'shop_price48',cost+op(0x6f,0x060003ed));save14(a,'shop_currency48',cost+op(0x6f,0x060003eb));a.mark(q)
