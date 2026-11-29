import base64
import struct
import sys

if len(sys.argv) != 2:
    print(f"Usage: python {sys.argv[0]} <save_file.dat>")
    sys.exit(1)

filename = sys.argv[1]

with open(filename, "r") as f:
    data = f.read()
raw = base64.b64decode(data[3:])

pos = 0

version = raw[pos]
pos += 1

xml_length = struct.unpack("<I", raw[pos:pos + 4])[0]
pos += 4

save_xml = raw[pos:pos + xml_length].decode("utf-8")
pos += xml_length

packs_length = struct.unpack("<I", raw[pos:pos + 4])[0]
pos += 4

packs_xml = raw[pos:pos + packs_length].decode("utf-8")
pos += packs_length

flag = raw[pos]

print(f"Version: {version}")
print(save_xml)
print(packs_xml)
print(f"Flag: {flag}")