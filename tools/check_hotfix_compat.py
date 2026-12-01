"""Read-only comparison against the supported hotfix before fixed-offset builds."""
import argparse
import ctypes
import hashlib
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "toolchain/python"))
import dnfile

def decode(path, library):
    raw = path.read_bytes()
    if len(raw) < 8 or len(raw) % 4:
        raise ValueError(f"Invalid hotfix size: {path}")
    data = ctypes.create_string_buffer(raw, len(raw))
    key = ctypes.create_string_buffer(b"Carryu998877123".ljust(16, b"\0"), 16)
    library.decode(data, len(raw) // 4, key)
    size = struct.unpack_from("<I", data.raw, len(raw) - 4)[0]
    if not 0 < size <= len(raw) - 4 or data.raw[:2] != b"MZ":
        raise ValueError(f"Not a supported hotfix container: {path}")
    return raw, data.raw[:size]

def tables(image):
    result = {}
    for table in ("TypeDef", "TypeRef", "MethodDef", "MemberRef", "Field",
                  "MethodSpec", "TypeSpec", "StandAloneSig"):
        rows = getattr(image.net.mdtables, table).rows
        result[table] = [
            tuple(getattr(value, "value", str(value)) for value in
                  (getattr(row, field, None) for field in
                   ("Name", "TypeName", "Signature", "Instantiation", "Rva")))
            for row in rows
        ]
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidate", type=Path)
    args = parser.parse_args()
    library = ctypes.CDLL(str(ROOT / "build/xxtea.so"))
    library.decode.argtypes = (ctypes.c_void_p, ctypes.c_size_t, ctypes.c_void_p)
    _, reference = decode(ROOT / "assets/original.bytes", library)
    raw, candidate = decode(args.candidate, library)
    print("SHA-256:", hashlib.sha256(raw).hexdigest(), flush=True)
    if candidate == reference:
        print("Compatible: decoded image matches supported baseline.")
        return 0
    old, new = (tables(dnfile.dnPE(data=image)) for image in (reference, candidate))
    for name in old:
        a, b = old[name], new[name]
        changes = sum(x != y for x, y in zip(a, b))
        if changes or len(a) != len(b):
            print(f"{name}: {len(a)} → {len(b)} rows, {changes} changed shared indices")
    print("Not certified for the fixed-offset builder. Reference files unchanged.")
    return 2

if __name__ == "__main__":
    sys.exit(main())
