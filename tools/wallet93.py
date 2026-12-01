# Record observed balance changes without changing the game's balance writes.
WALLET_RVA93 = 0x7ef7b
methods.append((WALLET_RVA93,0,code(WALLET_RVA93),0))
WALLET_COUNTERS93 = ['wallet_coin_in','wallet_coin_out','wallet_gem_in','wallet_gem_out']
PARSE_LONG93 = next(
  0x0a000001+i for i,row in enumerate(p.net.mdtables.MemberRef.rows)
  if str(row.Name)=='Parse' and str(getattr(row.Class.row,'TypeName',''))=='Int64'
  and row.Signature.value==bytes.fromhex('00010a0e'))
ROLE93 = op(0x28,0x0a0003f1)+op(0x7b,0x4003f46)

def day93():
 return now14()+i16(28800)+b'\x59'+i16(86400)+b'\x5b'

def wallet_key93(counter, day=None):
 return join28(pref_path30(s14(counter)),s14('diag28_sep'),str28(day93() if day is None else day,'Int32'))

def wallet_read93(counter, day=None):
 return wallet_key93(counter,day)+s14('wallet_zero')+op(0x28,PREF_GET30)

def wallet_update93():
 a=IL()
 a.add(ROLE93);a.jump(0x39,'done')
 for ident,field,label in [(1001,0x4003f3d,'gem'),(1002,0x4003f3c,'coin')]:
  a.add(b'\x03'+i16(ident));a.jump(0x40,label+'_next')
  old=b'\x02'+op(0x7b,field);new=b'\x04'
  a.add(new+old);a.jump(0x3b,'done')
  a.add(new+old);a.jump(0x44,label+'_out')
  for direction,delta in [('in',new+old),('out',old+new)]:
   if direction=='out':a.mark(label+'_out')
   key='wallet_'+label+'_'+direction
   total=wallet_read93(key)+op(0x28,PARSE_LONG93)+delta+b'\x59\x58'
   a.add(wallet_key93(key)+str28(total,'Int64')+op(0x28,0x0a00020a))
   save14(a,'wallet_dirty',b'\x17')
   a.jump(0x38,'done')
  a.mark(label+'_next')
 a.mark('done')
 return a.finish()

def wallet_export93():
 a=IL()
 a.add(ROLE93);a.jump(0x39,'done')
 elapsed14(a,'wallet_at',5,'done')
 save14(a,'wallet_at',now14())
 num14(a,'wallet_dirty');a.jump(0x39,'export')
 a.add(op(0x28,PREF_SAVE30));save14(a,'wallet_dirty',b'\x16')
 a.mark('export')
 fields=[str28(day93(),'Int32')]+[wallet_read93(k) for k in WALLET_COUNTERS93]
 parts=[fields[0]]
 for field in fields[1:]:parts.extend([s14('newline'),field])
 # Load prior days once per account and day. Local 0 is the day offset
 # and local 2 holds the completed history text.
 history_id=join28(str28(day93(),'Int32'),s14('diag28_sep'),str28(ROLE93,'Int64'))
 get14(a,'wallet_history_key');a.add(history_id+op(0x28,0x0a000085));a.jump(0x3a,'history_ready')
 a.add(s14('empty')+b'\x0c\x17\x0a')
 a.mark('history_loop')
 prev=day93()+b'\x06\x59'
 values=[wallet_read93(k,prev) for k in WALLET_COUNTERS93]
 row=join28(b'\x08',s14('newline'),values[0],s14('diag28_sep'),values[1],
            s14('diag28_sep'),values[2],s14('diag28_sep'),values[3])
 a.add(row+b'\x0c\x06\x17\x58\x0a')
 a.add(b'\x06'+i16(31));a.jump(0x3f,'history_loop')
 a.add(s14('wallet_history')+b'\x08'+op(0x28,0x06004ec1))
 a.add(s14('wallet_history_key')+history_id+op(0x28,0x06004ec1))
 a.mark('history_ready')
 a.add(s14('wallet_path')+join28(*parts,s14('wallet_history')+op(0x28,0x06004ec0))+op(0x28,write_token))
 a.mark('done')
 return a.finish()
