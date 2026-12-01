# Presentation blacklist requested by the user. Server red flags stay intact.
def red19():
 a=IL();exists(a,524288);a.jump(0x39,'native82');cfg=b'\x02\x03'+op(0x28,0x06006283);a.add(cfg);a.jump(0x39,'native82')
 def contains(value,word):return value+op(0x6f,LOWER28_TOKEN)+op(0x72,extra_strings['red82_'+word])+op(0x6f,CONTAINS16)
 for field in [0x040000ee,0x040000ef]:
  q='red82_'+str(field);value=cfg+op(0x7b,field);a.add(value+op(0x28,0x0a000290));a.jump(0x3a,q)
  for word in RED82_WORDS:a.add(contains(value,word));a.jump(0x3a,'hide82')
  a.mark(q)
 view=cfg+op(0x7b,0x040000ee);path=cfg+op(0x7b,0x040000ef)
 a.add(view+op(0x28,0x0a000290));a.jump(0x3a,'native82');a.add(path+op(0x28,0x0a000290));a.jump(0x3a,'native82')
 a.add(contains(view,'pass'));a.jump(0x3a,'pass_controls82');a.add(contains(path,'pass'));a.jump(0x39,'native82');a.mark('pass_controls82')
 for word in RED82_PASS:a.add(contains(path,word));a.jump(0x3a,'hide82')
 a.jump(0x38,'native82');a.mark('hide82');a.add(b'\x16\x2a');a.mark('native82');return a.finish()
