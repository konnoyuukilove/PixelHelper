# Actual ad candidates come from the native ad-exchange table. ResourceTips
# entries describe navigation and must never drive network advertisement probes.
_AD81_ARRAY=op(0x28,AD83_CONFIG)+op(0x6f,0x0a0004aa)+op(0x28,AD83_CAST)+op(0x28,AD83_ARRAY)
AD69_RESOURCE=0x02000001+next(j for j,t in enumerate(p.net.mdtables.TypeDef.rows) if str(t.TypeName)=='CommonADExchangeConfig')
AD83_ITEM_FIELD=0x04000273
# These IDs are established by the original RedDotController's concrete
# hero/item/chest/cheer setters; no guess based on a synthetic config path.
RED83_IDS=set([9,10,47,54,55,59,61,62,63,64,65,66,70,82,252,253,254])

def red_match83(a,cfg,hide,keep):
 # 0.87 user preference: every config marker, including actionable rewards.
 a.jump(0x38,hide)

_red82_fallback=red19
def red19():
 a=IL();exists(a,524288);a.jump(0x39,'native83')
 a.add(b'\x16\x2a');a.mark('native83');return a.finish()

def red_note83(a,cfg):
 q='red_sample102_'+str(len(a.code));elapsed14(a,'red_sample102',2,q);save14(a,'red_sample102',now14());inc14(a,'red_count83');details28(a,'red_cfg83',join28(str28(cfg+op(0x7b,0x040000e7),'Int32'),s14('diag28_sep'),cfg+op(0x7b,0x040000ee),s14('diag28_sep'),cfg+op(0x7b,0x040000ef)));a.mark(q)

def block_red22():
 # Actual config is already supplied to AddRedDot; do not depend on a second
 # JSON lookup. Block only the requested marker, never its button or reward.
 a=IL();exists(a,524288);a.jump(0x39,'native83');red_match83(a,b'\x04','hide83','native83')
 a.mark('hide83');a.add(b'\x2a');a.mark('native83');return a.finish()

def red_insert83(b,insert):
 c=b.raw_bytes[b.header_size:b.header_size+b.code_size];pos={};at=0
 for i in b.instructions:
  old=i.offset-b.header_size;pos[old]=at;n=i.opcode.name
  at+=len(insert.get(old,b''))+(5 if n.endswith('.s') and n.startswith(('br','beq','bne','bge','bgt','ble','blt','leave')) else i.size)
 pos[len(c)]=at;out=bytearray()
 for i in b.instructions:
  old=i.offset-b.header_size;out+=insert.get(old,b'');raw=c[old:old+i.size];n=i.opcode.name;v=i.operand
  if n.startswith(('br','beq','bne','bge','bgt','ble','blt','leave')) and isinstance(v,int):
   opcode=raw[0]+13 if n.endswith('.s') and raw[0]!=0xde else 0xdd if raw[0]==0xde else raw[0];out+=br(opcode,len(out),pos[v-b.header_size])
  elif n=='switch':
   end=len(out)+5+4*len(v);out+=b'\x45'+struct.pack('<I',len(v))+b''.join(struct.pack('<i',pos[z-b.header_size]-end) for z in v)
  else:out+=raw
 assert not b.exception_handlers
 return bytes(out)
# Force native local visibility false at the actual render entry. Its original
# destruction branch removes an already-instantiated RedDot_<id> too.
a=IL();red_match83(a,b'\x02','hide83','keep83');a.mark('hide83');red_note83(a,b'\x02');a.add(b'\x26\x16');a.mark('keep83')
rb83=body(0x3b7ec);site83=next(i.offset-rb83.header_size+5 for i in rb83.instructions if i.opcode.name=='callvirt' and i.operand.value==0x0600628b)
assert not any(x[0]==0x3b7ec for x in methods)
methods.append((0x3b7ec,524288,red_insert83(rb83,{site83:a.finish()}),0))
_presentation82=presentation22
def presentation22():
 c=_presentation82();a=IL();exists(a,524288);a.jump(0x39,'done83');elapsed14(a,'red_refresh83',2,'done83');save14(a,'red_refresh83',now14())
 # Main is the scene; MainUI holds first-charge and navigation controls. Revisit
 # both and the open view to remove markers created by late async callbacks.
 for key in ['red_main22','red_mainui83']:a.add(s14(key)+op(0x28,0x06004e2a))
 a.add(op(0x28,0x06004edd)+b'\x14'+op(0x28,0x0a000051));a.jump(0x3a,'done83')
 a.add(op(0x28,0x06004edd)+op(0x6f,0x0a000445)+op(0x28,0x06004e2a));a.mark('done83');return c+a.finish()

# Catch static prefab markers too. Visit only explicitly selected controls;
# keep nodes/references alive, and restore only nodes this worker hid on opt-out.
def sw83(s):return op(0x72,extra_strings['sweep83_'+s])
def snum83(a,key):
 q='sweepnum83_'+str(len(a.code));a.add(sw83(key)+op(0x28,0x06004ec0)+b'\x25'+op(0x28,0x0a000290));a.jump(0x39,q+'_parse');a.add(b'\x26\x16');a.jump(0x38,q+'_done');a.mark(q+'_parse');a.add(op(0x28,0x0a00017f));a.mark(q+'_done')
def ssave83(a,key,value):a.add(sw83(key)+str28(value,'Int32')+op(0x28,0x06004ec1))
def sweep_control83(a,view,selector,scene=False):
 q='sweep_root83_'+str(len(a.code));a.add(view);a.jump(0x39,q+'_done')
 root=view+sw83(selector)+(b'\x17' if scene else b'\x16')+b'\x14'+op(0x6f,0x0a00046d)
 a.add(root);a.jump(0x39,q+'_done')
 a.add(root+op(0x6f,0x0a00018e)+b'\x17'+op(0x6f,RED83_COMPONENTS)+b'\x0d');a.add(b'\x09');a.jump(0x39,q+'_done');a.add(b'\x16\x0a');a.mark(q+'_loop')
 a.add(b'\x06\x09\x8e\x69');a.jump(0x3c,q+'_done')
 transform=b'\x09\x06\x9a'+op(0x74,0x0100005c);go=transform+op(0x6f,0x0a00004f)
 a.add(transform);a.jump(0x39,q+'_next');a.add(go+b'\x14'+op(0x28,0x0a000051));a.jump(0x3a,q+'_next')
 name=transform+op(0x6f,0x0a0000b8)+op(0x6f,LOWER28_TOKEN)
 for word in SWEEP83_MARKERS:
  a.add(name+sw83(word)+op(0x28,0x0a000085) if word=='img_red' else name+sw83(word)+op(0x6f,CONTAINS16));a.jump(0x3a,q+'_marker')
 a.jump(0x38,q+'_next');a.mark(q+'_marker')
 key=sw83('egskip83_static_red_')+str28(go+op(0x6f,0x0a0007c3),'Int32')+op(0x28,0x0a0001cf)
 exists(a,524288);a.jump(0x39,q+'_restore')
 a.add(go+op(0x6f,0x0a000309));a.jump(0x39,q+'_next')
 a.add(key+s14('one25')+op(0x28,0x06004ec1));a.add(go+b'\x16'+op(0x6f,0x0a000050));inc14(a,'red_count83')
 details28(a,'red_cfg83',join28(sw83(selector),s14('diag28_sep'),name));a.jump(0x38,q+'_next')
 a.mark(q+'_restore');a.add(key+op(0x28,0x06004ec0)+s14('one25')+op(0x28,0x0a000085));a.jump(0x39,q+'_next')
 a.add(key+s14('empty')+op(0x28,0x06004ec1));a.add(go+b'\x17'+op(0x6f,0x0a000050))
 a.mark(q+'_next');a.add(b'\x06\x17\x58\x0a');a.jump(0x38,q+'_loop');a.mark(q+'_done')
def sweep83():
 a=IL();exists(a,524288);a.jump(0x3a,'sweep_enter83');snum83(a,'egskip83_red_sweep_armed');a.jump(0x39,'sweep_done83')
 a.mark('sweep_enter83');a.add(now14());snum83(a,'egskip83_red_sweep_at');a.add(b'\x59'+i16(2));a.jump(0x3f,'sweep_done83')
 ssave83(a,'egskip83_red_sweep_at',now14());ssave83(a,'egskip83_red_sweep_armed',b'\x17')
 for view_id,cls,selectors in SWEEP83_BINDINGS:
  base=sw83(view_id)+op(0x28,0x06004ee2)+op(0x75,type18(cls))
  for selector in selectors:sweep_control83(a,base,selector)
 base=op(0x28,0x06004ee3)+op(0x75,type18('MainScene'))
 for selector in ['Btn_mainafk_cheer','Btn_mainafk_package']:sweep_control83(a,base,selector,True)
 exists(a,524288);a.jump(0x3a,'sweep_done83');ssave83(a,'egskip83_red_sweep_armed',b'\x16')
 a.mark('sweep_done83');return a.finish()
_presentation83_base=presentation22
SWEEP83_SEGMENT={}
def presentation22():
 global SWEEP83_CODE
 c=_presentation83_base();z=sweep83();SWEEP83_CODE=z;SWEEP83_SEGMENT.update(start=len(c),length=len(z));return c+z
