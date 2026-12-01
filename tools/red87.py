# All red markers are presentation-only. Do not clear server reward flags.
RED87_SEGMENT={}
def sweep83():
 a=IL();exists(a,524288);a.jump(0x3a,'enter87');snum83(a,'egskip83_red_sweep_armed');a.jump(0x39,'done87')
 a.mark('enter87');a.add(now14());snum83(a,'egskip83_red_sweep_at');a.add(b'\x59'+i16(10));a.jump(0x3f,'done87')
 ssave83(a,'egskip83_red_sweep_at',now14());ssave83(a,'egskip83_red_sweep_armed',b'\x17')
 # Keep two arrays in the existing Object[] local; int locals 0/1 are cursors.
 a.add(b'\x18'+op(0x8d,0x0100000d)+b'\x0d')
 a.add(b'\x09\x16'+op(0x28,RED87_ROOTS)+b'\xa2\x16\x0a')
 roots=b'\x09\x16\x9a'
 # Object[] cell values are cast back to System.Object[] before array opcodes.
 # Use the native object-array TypeSpec already emitted by the metadata builder.
 objarray=next(0x1b000001+j for j,t in enumerate(p.net.mdtables.TypeSpec.rows) if t.Signature.value==b'\x1d\x1c')
 roots+=op(0x74,objarray);children=b'\x09\x17\x9a'+op(0x74,objarray)
 root=roots+b'\x06\x9a'+op(0x74,0x0100005c)
 a.mark('roots87');a.add(b'\x06'+roots+b'\x8e\x69');a.jump(0x3c,'finish87')
 a.add(root);a.jump(0x39,'nextroot87')
 # Every live root is traversed once. Inactive markers remain discoverable for opt-out.
 a.add(root+op(0x6f,0x0a000184)+b'\x14'+op(0x28,0x0a000051));a.jump(0x39,'nextroot87')
 a.add(b'\x09\x17'+root+b'\x17'+op(0x6f,RED83_COMPONENTS)+b'\xa2\x16\x0b')
 a.mark('nodes87');a.add(b'\x07'+children+b'\x8e\x69');a.jump(0x3c,'nextroot87')
 transform=children+b'\x07\x9a'+op(0x74,0x0100005c);go=transform+op(0x6f,0x0a00004f)
 a.add(transform);a.jump(0x39,'nextnode87');a.add(go+b'\x14'+op(0x28,0x0a000051));a.jump(0x3a,'nextnode87')
 name=transform+op(0x6f,0x0a0000b8)+op(0x6f,LOWER28_TOKEN)
 for word in SWEEP83_MARKERS:
  a.add(name+sw83(word)+op(0x28,0x0a000085) if word=='img_red' else name+sw83(word)+op(0x6f,CONTAINS16));a.jump(0x3a,'marker87')
 a.jump(0x38,'nextnode87');a.mark('marker87')
 key=sw83('egskip83_static_red_')+str28(go+op(0x6f,0x0a0007c3),'Int32')+op(0x28,0x0a0001cf)
 exists(a,524288);a.jump(0x39,'restore87');a.add(go+op(0x6f,0x0a000309));a.jump(0x39,'nextnode87')
 a.add(key+s14('one25')+op(0x28,0x06004ec1));a.add(go+b'\x16'+op(0x6f,0x0a000050));inc14(a,'red_count83');a.jump(0x38,'nextnode87')
 a.mark('restore87');a.add(key+op(0x28,0x06004ec0)+s14('one25')+op(0x28,0x0a000085));a.jump(0x39,'nextnode87')
 a.add(key+s14('empty')+op(0x28,0x06004ec1));a.add(go+b'\x17'+op(0x6f,0x0a000050))
 a.mark('nextnode87');a.add(b'\x07\x17\x58\x0b');a.jump(0x38,'nodes87')
 a.mark('nextroot87');a.add(b'\x06\x17\x58\x0a');a.jump(0x38,'roots87')
 a.mark('finish87');exists(a,524288);a.jump(0x3a,'done87');ssave83(a,'egskip83_red_sweep_armed',b'\x16')
 a.mark('done87');result=a.finish();RED87_SEGMENT['length']=len(result);return result
