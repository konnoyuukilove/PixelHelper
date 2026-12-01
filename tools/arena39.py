# Native arena formation lifecycle. Never call the multi-team adjustment callback
# for a single-team arena; the latter must submit through Btn_start's own handler.
ARENA39_INIT=0x11cc5c
ARENA39_TIMER=0xf503f
ARENA39_START=0xf2efc
ARENA39_ADJUST=0x11d4f8

# The delayed base-window callback and the derived multi-team callback cross
# their original private owner boundary. Keep tokens/signatures unchanged.
for token39 in [0x06006e29,0x06007263]:
 row39=p.net.mdtables.MethodDef.rows[(token39&0xffffff)-1].struct
 at39=row39.get_field_absolute_offset('Flags')-metaoff+MD_SHIFT34
 struct.pack_into('<H',meta,at39,(struct.unpack_from('<H',meta,at39)[0]&~7)|6)

def arena_guard39(a,end,typed=False,current=True):
 exists(a,65536);a.jump(0x39,end)
 if typed:
  a.add(b'\x02'+op(0x75,0x020010c0));a.jump(0x39,end)
 a.add(b'\x02'+op(0x7b,0x0a000448));a.jump(0x3a,end) # IsDisposed
 if current:a.add(op(0x28,0x06004edd)+b'\x02'+op(0x28,0x0a000051));a.jump(0x39,end)
 # Base callbacks require a typed reference before loading derived fields.
 target=b'\x02'+(op(0x74,0x020010c0) if typed else b'')
 for kind in [4,13,1001]:
  a.add(target+op(0x7b,0x40045d9)+i16(kind));a.jump(0x3b,end+'_kind')
 a.jump(0x38,end);a.mark(end+'_kind')
 a.add(b'\x02'+op(0x7b,0x4004491)+op(0x6f,0x06005c3d));a.jump(0x39,end)

def arena_queue39():
 a=IL();save14(a,'arena_stamp39',b'\x16')
 arena_guard39(a,'end',current=False)
 details28(a,'why_daily30',s14('arena_queue39'),True)
 # Native OnInit retains LockScreen(1013,600). Run after it returns and after
 # that lock expires, on Unity's own timer rather than a worker thread.
 a.add(i16(650)+b'\x6a\x02\xfe\x06'+struct.pack('<I',0x06006e29)+op(0x73,0x0a0000ab)+op(0x28,0x06004eee)+b'\x26')
 a.mark('end');a.add(b'\x2a');return a.finish()

def arena_relay39():
 a=IL();arena_guard39(a,'end',True)
 num14(a,'arena_stamp39');a.jump(0x3a,'end') # manual click already submitted
 a.add(b'\x02'+op(0x7b,0x4004491)+op(0x6f,0x06005bef));a.jump(0x39,'single')
 a.add(b'\x02'+op(0x74,0x020010c0)+op(0x28,0x06007263));a.jump(0x38,'end')
 a.mark('single');a.add(b'\x02\x14\x14'+op(0x28,0x06006df5))
 a.mark('end');a.add(b'\x2a');return a.finish()

def arena_submit_guard39(multi=False):
 a=IL();arena_guard39(a,'native',not multi)
 # Repeated automated/manual events share a bounded submission lease. Native
 # Start still restores its own input lock after 1s. A manual retry is possible
 # after 3s if a response was lost; automatic confirmation runs once per opening.
 num14(a,'arena_stamp39');a.jump(0x39,'submit')
 a.add(now14());num14(a,'arena_stamp39');a.add(b'\x59'+i16(3));a.jump(0x3c,'submit')
 details28(a,'why_daily30',s14('arena_duplicate39'),True);a.add(b'\x2a')
 a.mark('submit');save14(a,'arena_stamp39',now14())
 details28(a,'why_daily30',s14('arena_adjust39' if multi else 'arena_submit39'),True)
 a.mark('native');return a.finish()

original39=code(ARENA39_INIT);assert original39[-1]==0x2a
# Byte-for-byte native initialization, including the original 600ms lock.
methods.append((ARENA39_INIT,65536,original39[:-1]+b'\x00'+arena_queue39(),0))
for rva39 in [ARENA39_TIMER,ARENA39_START,ARENA39_ADJUST]:
 methods.append((rva39,0,code(rva39),0))

def arena_before39(rva):
 if rva==ARENA39_START:return arena_submit_guard39()
 if rva==ARENA39_ADJUST:return arena_submit_guard39(True)
 return b''

# The timer's original early disposed return, unlock and button repair run before
# the appended relay. Its later native 1000ms invocation sees the submission
# stamp and cannot submit a second battle.
native_timer39=code(ARENA39_TIMER);assert native_timer39[-1]==0x2a
methods[:]=[(rv,65536,native_timer39[:-1]+b'\x00'+arena_relay39(),0) if rv==ARENA39_TIMER else (rv,bit,c,shift) for rv,bit,c,shift in methods]
