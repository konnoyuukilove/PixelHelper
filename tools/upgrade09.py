from pathlib import Path
p=Path('egskip/tools/build_runtime.py');s=p.read_text()
a=s.index('for rva,bit in [(0x8280c');z=s.index('# Main-scene formation',a)
s=s[:a]+"methods.append((0x18efe0,2,code(0x18efe0,template),0))\n"+s[z:]
a=s.index(' if rva in [0x8280c');z=s.index(' elif rva in [0x124c54',a)
s=s[:a]+s[z:].replace(' elif rva in [0x124c54',' if rva in [0x124c54',1)
s=s.replace('4097,8192,16384]:','4097,8192,16384,32768,65536]:')
s=s.replace("close_later(b'\\x07',0x06006a2c)","close_later(b'\\x07')")
s=s.replace(' due(a,2);dispatch_base(a);',' dispatch_base(a);')
# Native arena standard skip only; ordinary/core battle methods are no longer rewritten.
needle='\nfor rva,bit,changed,extra_shift in methods:'
add='''
# V09: native ordinary StartBattle and DoBattleEnd remain untouched.
# BattleWindow's own manual-skip handler uses its bound Battle object.
native_arena=code(0xccddf);assert native_arena[-1]==0x2a
arena_skip=op(0x73,0x0600814a)+b'\\x25\\x02'+op(0x72,tok_at(0xcccbc,0x2c))+b'\\x16\\x14'+op(0x6f,0x0a00046d)+op(0x6f,0x2b0003e7)+op(0x7d,0x04005073)+b'\\x14\\x14'+op(0x28,0x0600814b)
# Bind the exact native Battle reference via the original closure held in OnInit.
# The original prefab child name is read from OnInit below, verified by the build assertion.
methods.append((0xccddf,16384,native_arena[:-1]+arena_skip+b'\\x2a',0))
# Feeding: accelerate only presentation, keep server updates and completion listeners.
methods.append((0x12a230,32768,patched(0x12a230,[(a,a+5,b'\\x22'+struct.pack('<f',30.0)) for a in [0x6e,0x8e,0xbf,0xdf]]),0))
methods.append((0x129d3c,32768,patched(0x129d3c,[(a,a+5,b'\\x22'+struct.pack('<f',30.0)) for a in [0x48,0x74]]),0))
methods.append((0x129df8,32768,patched(0x129df8,[(0x170,0x175,b'\\x22'+struct.pack('<f',0.02))]),0))
methods.append((0x12a3ca,32768,patched(0x12a3ca,[(0x12,0x17,b'\\x22'+struct.pack('<f',30.0))]),0))
# Formation page: initialize the existing team, then invoke the existing Confirm handler.
c=code(0x11cc2c);assert c[-1]==0x2a
confirm=IL();confirm.add(b'\\x02'+op(0x7b,0x040045d8)+b'\\x1a');confirm.jump(0x3b,'go')
confirm.add(b'\\x02'+op(0x7b,0x040045d8)+b'\\x1f\\x09');confirm.jump(0x40,'end')
confirm.mark('go');confirm.add(b'\\x02'+op(0x7b,0x04004490)+op(0x6f,0x06005c3d));confirm.jump(0x39,'end')
confirm.add(b'\\x02\\x14\\x14'+op(0x28,0x06006df5));confirm.mark('end');confirm.add(b'\\x2a')
methods.append((0x11cc2c,65536,c[:-1]+b'\\x00'+confirm.finish(),0))
# Run the next refresh AFTER the server update and original list binding; keep the 1s countdown unchanged.
methods.append((0xef7db,4096,b'',0))
methods.append((0xeefbc,4096,patched(0xeefbc,[(0x1,0x3,b'\\x1f\\x10')]),0))
'''
s=s.replace(needle,'\n'+add+needle)
s=s.replace(' if rva==0x18efe0:changed=tower_win_changed()', " if rva==0xef7db:changed=code(rva)[:-1]+auto_dispatch()+b'\\x2a'\n if rva==0x18efe0:changed=tower_win_changed()")
s=s.replace('b.local_var_sig_tok.value if b.local_var_sig_tok else 0)', '(body(0xef7e4).local_var_sig_tok.value if rva==0xef7db else b.local_var_sig_tok.value if b.local_var_sig_tok else 0))')
s=s.replace("'runtime_manifest_v07.json']", "'runtime_manifest_v07.json','runtime_manifest_v08.json']")
# Standalone arena window is only used for normal arena battle type 6.
s=s.replace(' if rva in [0x124c54,0x19de38]:'," if rva==0xccddf:\n  exists(a,16384);a.jump(0x39,'no');a.add(op(0x28,0x0a0004bf)+op(0x6f,0x06005c93)+b'\\x1c');a.jump(0x40,'no');a.add(b'\\x17');a.jump(0x38,'test');a.mark('no');a.add(b'\\x16')\n elif rva in [0x124c54,0x19de38]:")
p.write_text(s)
