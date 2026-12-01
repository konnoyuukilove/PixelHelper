# Mine's native EmbattleType=9 defaults to a COPY of main formation, not
# BossBattleData (world-boss response 33702). Build request-only objects.
MINE_SLOTS38=op(0x28,0x0a0000bb)+op(0x7b,0x4003d3a)
MINE_SLOT_REFS38=fl16(0x4003d3a)
MINE_HERO_REFS38=fl16(0x4003c9b)
MINE_HEROS38=inst16('HeroData')+b'\x16\x16'+op(0x6f,0x06005fc6)
def mine_quota38():
 return i16(6)+MINE_SLOTS38+op(0x6f,MINE_SLOT_REFS38[0])+op(0x28,0x0a00033d)+MINE_HEROS38+op(0x6f,MINE_HERO_REFS38[0])+op(0x28,0x0a00033d)
def mine_sorted38():
 def sort38(method):return b'\x25'+op(0x7e,0x40051db)+b'\xfe\x06'+struct.pack('<I',method)+op(0x73,0x0a00063b)+op(0x6f,0x0a00063c)
 # Native one-key: strongest N by Power, then order this chosen set by attack.
 a=IL();a.add(op(0x73,0x0a000636))
 for j in range(6):
  q='strong38_'+str(j);a.add(mine_quota38()+i16(j));a.jump(0x3e,q)
  a.add(b'\x25'+MINE_HEROS38+sort38(0x60082d7)+i16(j)+op(0x6f,MINE_HERO_REFS38[1])+op(0x6f,0x0a000639));a.mark(q)
 a.add(sort38(0x60082d8));return a.finish()
def mine_team38():
 a=IL();a.add(op(0x73,0x0a0005e1));a.add(MINE_SLOTS38);a.jump(0x39,'done')
 # Preserve the current line-up when it already fills the available slots.
 for i in range(6):
  q='copy38_'+str(i);a.add(MINE_SLOTS38+op(0x6f,MINE_SLOT_REFS38[0])+i16(i));a.jump(0x3e,q)
  src=MINE_SLOTS38+i16(i)+op(0x6f,MINE_SLOT_REFS38[1]);a.add(src);a.jump(0x39,q);a.add(src+op(0x6f,0x060004af));a.jump(0x39,q)
  a.add(b'\x25'+op(0x73,0x060004bb))
  for get,setter in [(0x060004af,0x060004b0),(0x060004b1,0x060004b2),(0x060004b3,0x060004b4),(0x060004b5,0x060004b6)]:a.add(b'\x25'+src+op(0x6f,get)+op(0x6f,setter))
  a.add(op(0x6f,0x0a0005e2));a.mark(q)
 a.add(inst16('HeroData')+op(0x7b,0x4003c9b));a.jump(0x39,'done');a.add(b'\x25'+op(0x6f,LTEAM18[0])+mine_quota38());a.jump(0x41,'done')
 # Clear only this new request list; never mutate the saved main/arena roster.
 a.add(b'\x25'+op(0x6f,0x0a000f13))
 for i in range(6):
  q='auto38_'+str(i);a.add(mine_quota38()+i16(i));a.jump(0x3e,q)
  src=MINE_SLOTS38+i16(i)+op(0x6f,MINE_SLOT_REFS38[1]);a.add(src);a.jump(0x39,q)
  hero=mine_sorted38()+i16(i)+op(0x6f,MINE_HERO_REFS38[1]);a.add(hero);a.jump(0x39,q)
  a.add(b'\x25'+op(0x73,0x060004bb))
  for val,setter in [(hero+op(0x6f,0x06000542),0x060004b0),(src+op(0x6f,0x060004b1),0x060004b2),(hero+op(0x6f,0x06000544),0x060004b4),(hero+op(0x6f,0x0600055c),0x060004b6)]:a.add(b'\x25'+val+op(0x6f,setter))
  a.add(op(0x6f,0x0a0005e2));a.mark(q)
 a.mark('done');return a.finish()
