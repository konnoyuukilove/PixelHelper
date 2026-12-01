# Foreground ownership: the mine and a new main challenge cannot own the UI together.
MINE_WINDOWS63=['MineWindow','MinePetCatchWindow','MineScienceWindow','MineScienceUpgradeWindow','MineSweeperWindow','MineTaskWindow','MineAvoidWindow']
def mine_scene_guard63(a,skip):
 # With every relevant feature off and no in-flight mine action, retain native behavior.
 q='mine_scope63_'+str(len(a.code));exists(a,32);exists(a,2097152);a.add(b'\x60');exists(a,262144);a.add(b'\x60');num14(a,'ore_wait48');a.add(b'\x60');a.jump(0x39,q)
 manual_busy18(a,MINE_WINDOWS63,skip)
 num14(a,'ore_wait48');a.jump(0x3a,skip);a.mark(q)

_main_entry63=main_request21
def main_request21():
 a=IL();mine_scene_guard63(a,'mine_block63');a.add(_main_entry63());a.jump(0x38,'mine_done63');a.mark('mine_block63');a.add(b'\x2a');a.mark('mine_done63');return a.finish()
_direct_poll63=direct_prefix
def direct_prefix():
 a=IL();mine_scene_guard63(a,'mine_done63');a.add(_direct_poll63());a.mark('mine_done63');return a.finish()
_recover63=recover_main19
def recover_main19():
 a=IL();mine_scene_guard63(a,'mine_done63');a.add(_recover63());a.mark('mine_done63');return a.finish()
_combat63=combat_guard27
def combat_guard27(a,done):
 mine_scene_guard63(a,done);_combat63(a,done)

def ore_receipt63(a,phase):
 q='ore_receipt63_'+str(len(a.code));get14(a,'ore_action_nonce63');a.add(op(0x28,0x0a000290));a.jump(0x3a,q)
 ore_text49(a,'ore_receipt_value63',join28(getter_nonce63(),s14('newline'),s14(phase),s14('newline'),str28(read17('ore_index48'),'Int32'),s14('newline'),str28(read17('ore_grid48'),'Int32'),s14('newline'),str28(read17('ore_tool49'),'Int32'),s14('newline')))
 a.mark(q)
def getter_nonce63():return s14('ore_action_nonce63')+op(0x28,0x06004ec0)

# Export on the protected main-thread timer, never do file I/O in a native ACK callback.
def ore_publish_receipt63(a):
 q='ore_publish_receipt63_'+str(len(a.code));get14(a,'ore_receipt_value63');a.add(op(0x28,0x0a000290));a.jump(0x3a,q)
 get14(a,'ore_receipt_value63');get14(a,'ore_receipt_exported63');a.add(op(0x28,0x0a000085));a.jump(0x3a,q)
 ore_file49(a,'ore_receipt_path63',s14('ore_receipt_value63')+op(0x28,0x06004ec0));ore_text49(a,'ore_receipt_exported63',s14('ore_receipt_value63')+op(0x28,0x06004ec0));a.mark(q)
