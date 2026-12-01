"""Map patched method identities to a new hotfix without changing either file."""
import json
from collections import defaultdict
from check_hotfix_compat import ROOT, Path, decode, ctypes, dnfile, sys
from dncil.cil.body.reader import read_method_body_from_bytes

def index(image, entries, typename):
    result = defaultdict(list)
    types=image.net.mdtables.TypeDef.rows
    parents={r.NestedClass.row_index:r.EnclosingClass.row_index
             for r in image.net.mdtables.NestedClass.rows}
    def qualified(index):
        owner=types[index-1]
        name=str(owner.TypeName)
        return qualified(parents[index])+"+"+name if index in parents else name
    for owner_id, owner in enumerate(types,1):
        for entry in getattr(owner, entries):
            row = entry.row
            key = (str(owner.TypeNamespace), qualified(owner_id),
                   str(row.Name), row.Signature.value.hex())
            result[key].append((entry.row_index, row))
    return result

def main():
    lib = ctypes.CDLL(str(ROOT / 'build/xxtea.so'))
    lib.decode.argtypes = (ctypes.c_void_p, ctypes.c_size_t, ctypes.c_void_p)
    old, new = [dnfile.dnPE(data=decode(path, lib)[1])
                for path in (ROOT / 'assets/original.bytes', Path(sys.argv[1]))]
    manifest = json.loads((ROOT / 'runtime_manifest.json').read_text())
    targets = {item['original_rva'] for item in manifest['methods']}
    mapping = {}
    for name, attr in [('methods', 'MethodList'), ('fields', 'FieldList')]:
        a, b = index(old, attr, name), index(new, attr, name)
        rows = []
        for key, originals in a.items():
            matches = b.get(key, [])
            for old_id, original in originals:
                if name == 'methods' and original.Rva not in targets:
                    continue
                item = {'identity': key, 'old_index': old_id}
                if len(originals) == len(matches) == 1:
                    new_id, updated = matches[0]
                    item['new_index'] = new_id
                    if name == 'methods':
                        item.update(old_rva=original.Rva, new_rva=updated.Rva)
                        bodies = [read_method_body_from_bytes(image.get_data(row.Rva, 150000))
                                  for image, row in [(old, original), (new, updated)]]
                        item['same_instructions'] = [i.opcode.name for i in bodies[0].instructions] == [
                            i.opcode.name for i in bodies[1].instructions]
                else:
                    item['review'] = f'{len(originals)} old, {len(matches)} new candidates'
                rows.append(item)
        mapping[name] = rows
        resolved = sum('new_index' in r for r in rows)
        print(f'{name}: {resolved}/{len(rows)} unique matches', file=sys.stderr)
    print(json.dumps(mapping, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
