import os, glob, sys, struct

def jpeg_size(path):
    data = open(path,'rb').read()
    i = 0
    # find SOF
    n = len(data)
    i = data.find(b'\xff\xd8')
    if i < 0: return None
    i += 2
    while i < n:
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i+1]
        if marker in (0xD8, 0xD9):
            i += 2
            continue
        if 0xD0 <= marker <= 0xD9:
            i += 2
            continue
        if i+4 > n: break
        seglen = struct.unpack('>H', data[i+2:i+4])[0]
        if marker in (0xC0,0xC1,0xC2,0xC3,0xC5,0xC6,0xC7,0xC9,0xCA,0xCB,0xCD,0xCE,0xCF):
            # SOF
            h = struct.unpack('>H', data[i+5:i+7])[0]
            w = struct.unpack('>H', data[i+7:i+9])[0]
            return w, h
        i += 2 + seglen
    return None

d = sys.argv[1]
for f in sorted(glob.glob(os.path.join(d,'*.jpg'))):
    sz = os.path.getsize(f)
    dim = jpeg_size(f)
    print(f"{os.path.basename(f)}\t{dim}\t{sz//1024}KB")
