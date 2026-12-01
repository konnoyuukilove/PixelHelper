# Distinguish the personal daily bargain from the guild-wide moving purchase price.
# All prices use the native signed CurPrice Int32; never inventory/UInt64 arithmetic.
ACK27[35768]='guild_buy55';ACK27_RVAS.add(handler14('35768'))
group47('guild_data27',5,'guild_buy55')
MUT30['guild_buy55']='guild_bargain'
GUILD55_DATA=inst16('GuildBargainData');GUILD55_ITEMS=gl16(0x06005eb9)
def guild55_wait(a,seconds=300):
 save14(a,'guild_due27',now14()+i16(seconds)+b'\x58');wait30(a,'guild_bargain',seconds);a.jump(0x38,'guild_done27')
def guild27(a):
 serial_allowed47(a,'guild_data27','guild_done27')
 # Read-only/native server operations also work while the bargain market is open.
 guild=G17+op(0x6f,0x06005f14);a.add(guild);a.jump(0x39,'guild_done27')
 num14(a,'guild_schema55');a.jump(0x3a,'guild_migrated55');save14(a,'guild_schema55',b'\x17');save14(a,'guild_ready27',b'\x16');save14(a,'guild_due27',b'\x16');a.mark('guild_migrated55')
 a.add(guild+op(0x6f,0x06002609));a.jump(0x39,'guild_bargain_check27');elapsed14(a,'guild_at27',60,'guild_done27');save14(a,'guild_at27',now14());req16(a,'guild_sign27',send14(0x060026ed),0)
 # The old daily done flag only proved 'Bargained', not 'Bought'. Do not use it
 # to skip a shared market whose price may become negative later in the day.
 a.mark('guild_bargain_check27');a.add(now14());num14(a,'guild_due27');a.jump(0x3f,'guild_done27');fresh17(a,'guild_ready27',15,'guild_query27')
 data=GUILD55_DATA;day=data+op(0x6f,0x06005ec5);price=data+op(0x6f,0x06005eb7);deadline=data+op(0x6f,0x06005ec3)
 a.add(data+op(0x6f,0x06005ec1));a.jump(0x3a,'guild_personal55')
 num14(a,'guild_bought_day55');a.add(day);a.jump(0x3b,'guild_personal55')
 a.add(day+b'\x16');a.jump(0x3e,'guild_personal55')
 a.add(data+op(0x6f,0x06005ebb)+i16(1001));a.jump(0x40,'guild_personal55')
 a.add(price+b'\x16');a.jump(0x3c,'guild_personal55') # >=0: not authorized
 # Native 35764 handler converts refresh seconds into an absolute deadline.
 a.add(deadline+now14()+b'\x6a');a.jump(0x3e,'guild_personal55')
 items=data+op(0x6f,0x06005eb9);a.add(items);a.jump(0x39,'guild_personal55');a.add(items+op(0x6f,GUILD55_ITEMS[0]));a.jump(0x39,'guild_personal55')
 save14(a,'guild_buy_day55',day);save14(a,'guild_buy_price55',price);save14(a,'guild_ready27',b'\x16');save14(a,'guild_due27',now14()+i16(60)+b'\x58')
 details28(a,'why_daily30',join28(s14('guild_buy_detail55'),str28(day,'Int32'),s14('diag28_sep'),str28(price,'Int32')),True)
 req16(a,'guild_buy55',msg16(0x060027d2,(0x060027cf,day),(0x060027d1,price)),0,day)
 a.mark('guild_personal55');a.add(data+op(0x6f,0x06005ebf));a.jump(0x3a,'guild_bargained55')
 a.add(day+b'\x16');a.jump(0x3e,'guild_wait55')
 save14(a,'guild_ready27',b'\x16');save14(a,'guild_due27',now14()+i16(60)+b'\x58');req16(a,'guild_bargain27',msg16(0x060027c4,(0x060027c3,day)),0,day)
 a.mark('guild_bargained55');a.add(data+op(0x6f,0x06005ec1));a.jump(0x3a,'guild_complete55');num14(a,'guild_bought_day55');a.add(day);a.jump(0x40,'guild_wait55')
 a.mark('guild_complete55');complete30(a,'guild_bargain');a.add(deadline+now14()+b'\x6a');a.jump(0x3e,'guild_wait55');save14(a,'guild_due27',deadline+b'\x69');release30(a,'guild_bargain');a.jump(0x38,'guild_done27')
 a.mark('guild_wait55');guild55_wait(a)
 a.mark('guild_query27');save14(a,'guild_due27',now14()+i16(60)+b'\x58');req16(a,'guild_data27',send14(0x060027a5),0)
 a.mark('guild_done27')
_ack_before55=ack27
def ack27(rv):
 if rv not in {handler14('35764'),handler14('35766'),handler14('35768')}:return _ack_before55(rv)
 kind={handler14('35764'):'guild_data27',handler14('35766'):'guild_bargain27',handler14('35768'):'guild_buy55'}[rv]
 a=IL();exists(a,262144);a.jump(0x39,'done')
 # Manual market refreshes are usable observations too. Clear/reconcile only
 # this request's pending kind; unrelated work remains serialized.
 save14(a,'guild_ready27',now14() if kind=='guild_data27' else b'\x16');save14(a,'guild_due27',b'\x16')
 eq14(a,'pending',kind,'match');a.jump(0x38,'done');a.mark('match')
 if kind=='guild_buy55':save14(a,'guild_bought_day55',read17('guild_buy_day55'))
 save14(a,'service_turn',i16(5));set14(a,'pending','empty');note14(a,'ready');a.mark('done');return a.finish()
