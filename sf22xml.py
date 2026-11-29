import base64
import struct

def convert_sf_to_xml(dat_text):
    raw = base64.b64decode(dat_text[3:])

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

    flag = raw[pos]

    return (
        f"Version: {version}\n\n"
        + save_xml
        + "\n\n"
        + packs_xml
        + f"\n\nFlag: {flag}"
    )