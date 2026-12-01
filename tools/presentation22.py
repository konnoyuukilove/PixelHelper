# Refresh already-instantiated config markers, not just future boolean decisions.
def block_red22():return b''
def close_chain22():return b''
def presentation22():
 a=IL()
 a.mark('red')
 # Run on the native 1s timer, including when the daily worker is disabled.
 # Re-run after either toggle transition so native markers restore on opt-out.
 exists(a,524288);a.add(op(0x8c,0x0100014a)+op(0x6f,0x0a0000ec));get14(a,'presentation22_mask');a.add(op(0x28,0x0a000085));a.jump(0x39,'refresh')
 a.jump(0x38,'done');a.mark('refresh');save14(a,'presentation22_at',now14());save14(a,'presentation22_mask',op(0x72,paths[524288])+op(0x28,0x0a0000e1))
 a.add(s14('red_main22')+op(0x28,0x06004e2a));a.add(op(0x28,0x06004edd)+b'\x14'+op(0x28,0x0a000051));a.jump(0x3a,'done');a.add(op(0x28,0x06004edd)+op(0x6f,0x0a000445)+op(0x28,0x06004e2a))
 a.mark('done');return a.finish()
for rv in [0x3b92c,0xd9998]:
 assert not any(x[0]==rv for x in methods)
 methods.append((rv,0,code(rv),0))
# Generic view navigation can bypass the controller open method; close after native init too.
assert not any(x[0]==0xd844c for x in methods)
methods.append((0xd844c,262144,code(0xd844c),0))

def quarantine23(a):
 # Automatic send markers never survive into the next scheduling turn.
 save14(a,'activity_sending25',b'\x16')
