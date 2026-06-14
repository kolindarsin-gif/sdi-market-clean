import os, sys, binascii, hashlib, zipfile
path = os.path.join(os.path.dirname(__file__), 'downloaded_apks', 'sdi_market_real.apk')
if not os.path.exists(path):
    print('ERROR: file not found:', path)
    sys.exit(1)
size = os.path.getsize(path)
print('Path:', path)
print('Size bytes:', size)
with open(path, 'rb') as f:
    data = f.read()
sha256 = hashlib.sha256(data).hexdigest()
print('SHA256:', sha256)
# Magic and hexdump first 256 bytes
first = data[:256]
print('\nFirst 32 bytes (hex):', binascii.hexlify(first[:32]).decode())

# Pretty hexdump of first 256 bytes
def hexdump(b):
    lines = []
    for i in range(0, len(b), 16):
        chunk = b[i:i+16]
        hexbytes = ' '.join(f"{x:02x}" for x in chunk)
        ascii_rep = ''.join((chr(x) if 32 <= x < 127 else '.') for x in chunk)
        lines.append(f"{i:04x}  {hexbytes:<48}  {ascii_rep}")
    return '\n'.join(lines)
print('\nHexdump (first 256 bytes):\n')
print(hexdump(first))

# Inspect zip entries
print('\nZIP entries:')
with zipfile.ZipFile(path, 'r') as z:
    infos = z.infolist()
    for info in infos:
        print(f"- {info.filename}  | uncompressed: {info.file_size} bytes | compressed: {info.compress_size} bytes | CRC: {info.CRC:08x}")
    # show AndroidManifest.xml raw header if present
    target = 'AndroidManifest.xml'
    if target in [i.filename for i in infos]:
        raw = z.read(target)
        print('\nAndroidManifest.xml (first 256 bytes hex):')
        print(binascii.hexlify(raw[:256]).decode())
    else:
        print('\nAndroidManifest.xml not found in archive entries')

print('\n--- Done ---')
