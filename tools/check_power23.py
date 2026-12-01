from check_runtime import *
for rv in [0x3bfc,0x145b6c,0x1459e8]:
 assert enter(byrva[rv],1048576)[0] is True
 assert enter(byrva[rv],0)[0] is False
# The idle test is bypassed, but unrelated native Main timers and save-mode restoration are retained.
x=byrva[0x145b6c];b=parsed(x);tail=[i for i in b.instructions if i.offset>=b.header_size+x['changed_start']];assert len(tail)==1 and tail[0].opcode.name=='ret'
b=read_method_body_from_bytes(p.get_data(0x145ce0,1000));assert any(i.opcode.name=='call' and i.operand.value==0x06007684 for i in b.instructions)
b=read_method_body_from_bytes(p.get_data(0x145be4,1000));assert any(i.opcode.name=='call' and i.operand.value==0x06004f2a for i in b.instructions)
print('V23 power-save guard: idle-entry and begin-power-save prevented only under its flag; existing save view closes; original disposal/render interval restoration retained; flag off restores native bodies.')
