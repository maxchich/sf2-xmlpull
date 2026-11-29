import base64
import struct
import sys
import re

if len(sys.argv) < 2:
    print(f"Usage: python {sys.argv[0]} <input.xml> [output.dat]")
    sys.exit(1)

xml_file = sys.argv[1]
output_file = sys.argv[2] if len(sys.argv) >= 3 else None

try:
    version = int(input("Enter version byte: "))
    flag = int(input("Enter flag byte: "))
except ValueError:
    print("Version and flag must be numbers.")
    sys.exit(1)

if not (0 <= version <= 255):
    print("Version must be between 0 and 255.")
    sys.exit(1)

if not (0 <= flag <= 255):
    print("Flag must be between 0 and 255.")
    sys.exit(1)

with open(xml_file, "r", encoding="utf-8") as f:
    xml = f.read()

root_match = re.search(r"(<Root\b.*?</Root>)", xml, re.DOTALL)
pack_match = re.search(r"(<Packs\b.*?</Packs>)", xml, re.DOTALL)

if not root_match:
    print("Error: Could not find <Root></Root>")
    sys.exit(1)

if not pack_match:
    print("Error: Could not find <Pack></Pack>")
    sys.exit(1)

save_xml = root_match.group(1)
packs_xml = pack_match.group(1)

save_bytes = save_xml.encode("utf-8")
packs_bytes = packs_xml.encode("utf-8")

raw = bytearray()

raw.append(version)

raw += struct.pack("<I", len(save_bytes))
raw += save_bytes

raw += struct.pack("<I", len(packs_bytes))
raw += packs_bytes

raw.append(flag)

encoded = base64.b64encode(raw).decode("ascii")

dat = "SF2" + encoded

# Print result
print("\n===== GENERATED DAT =====\n")
print(dat)
print("\n===== END DAT =====")

# Optional save
if output_file:
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(dat)

    print(f"\nSaved to: {output_file}")