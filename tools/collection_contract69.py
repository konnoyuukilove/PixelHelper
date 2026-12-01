"""Reject nonexistent list accessors on enumerable-only CLR interfaces."""
def compressed69(data,pos):
 x=data[pos]
 if x<128:return x,pos+1
 if x<192:return ((x&63)<<8)|data[pos+1],pos+2
 return ((x&31)<<24)|(data[pos+1]<<16)|(data[pos+2]<<8)|data[pos+3],pos+4

def member_owner69(image,member):
 parent=member.Class
 if parent.table.name in ['TypeRef','TypeDef']:return str(parent.row.TypeName)
 if parent.table.name!='TypeSpec':return ''
 signature=parent.row.Signature.value
 if signature[:2] not in [b'\x15\x12',b'\x15\x11']:return ''
 coded,_=compressed69(signature,2);kind=coded&3
 table={0:image.net.mdtables.TypeDef,1:image.net.mdtables.TypeRef,2:image.net.mdtables.TypeSpec}.get(kind)
 if table is None:return ''
 row=table.rows[(coded>>2)-1]
 return str(row.TypeName) if hasattr(row,'TypeName') else ''

def invalid_collection_refs69(image):
 result=[]
 for index,member in enumerate(image.net.mdtables.MemberRef.rows):
  name=str(member.Name);owner=member_owner69(image,member)
  if owner in ['IEnumerable`1','IEnumerator`1','IEnumerable','IEnumerator'] and name in ['get_Count','get_Item']:
   result.append((0x0a000001+index,owner,name))
 return result
