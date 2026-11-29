import base64
import struct
import re

def convert_xml_to_sf(xml, version, flag):

    root_match = re.search(r"(<Root\b.*?</Root>)", xml, re.DOTALL)
    pack_match = re.search(r"(<Packs\b.*?</Packs>)", xml, re.DOTALL)

    if not root_match:
        return "Error: Could not find <Root></Root>"

    if not pack_match:
        return "Error: Could not find <Packs></Packs>"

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

    return "SF2" + encoded