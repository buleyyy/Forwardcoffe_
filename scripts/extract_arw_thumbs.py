import struct, os, glob, sys

def extract_thumbs(arw_path):
    data = open(arw_path, 'rb').read()
    if data[0:2] not in (b'II', b'MM'):
        return []
    endian = '<' if data[0:2]==b'II' else '>'
    magic = struct.unpack(endian+'H', data[2:4])[0]
    if magic not in (42, 0x2A2A, 0x4F52):  # ORF? keep loose
        pass
    results = []
    # collect IFD offsets to visit
    offsets = set()
    try:
        off = struct.unpack(endian+'I', data[4:8])[0]
        offsets.add(off)
    except Exception:
        pass
    # parse all IFDs reachable
    def read_ifd(ifd_off):
        if ifd_off == 0 or ifd_off >= len(data):
            return []
        try:
            n = struct.unpack(endian+'H', data[ifd_off:ifd_off+2])[0]
        except Exception:
            return []
        entries = []
        base = ifd_off + 2
        for i in range(n):
            e = base + i*12
            if e+12 > len(data):
                break
            tag, typ, count, val = struct.unpack(endian+'HHII', data[e:e+12])
            entries.append((tag, typ, count, val, e))
        # next IFD
        next_off_pos = base + n*12
        if next_off_pos+4 <= len(data):
            try:
                nxt = struct.unpack(endian+'I', data[next_off_pos:next_off_pos+4])[0]
                if 0 < nxt < len(data) and nxt not in offsets:
                    offsets.add(nxt)
            except Exception:
                pass
        return entries

    # iterate offsets until stable
    all_entries = []
    processed = set()
    queue = [struct.unpack(endian+'I', data[4:8])[0]]
    while queue:
        o = queue.pop()
        if o in processed or o==0 or o>=len(data):
            continue
        processed.add(o)
        ents = read_ifd(o)
        all_entries.append((o, ents))
        # sub-ifds via tag 0x014A (SubIFDs) and 0x8769 (ExifIFD) and 0x8825 (GPS)
        for tag, typ, count, val, e in ents:
            if tag in (0x014A, 0x8769, 0x8825):
                # val is offset (if count==1) else array; handle single
                if count == 1:
                    if val not in processed:
                        queue.append(val)
                else:
                    # read array of offsets
                    # type 4 = LONG
                    arr_off = val
                    for j in range(count):
                        try:
                            oo = struct.unpack(endian+'I', data[arr_off+j*4:arr_off+j*4+4])[0]
                            if oo not in processed:
                                queue.append(oo)
                        except Exception:
                            break
    # Now find JPEG thumbnail: tags 0x0201 (JPEGInterchangeFormat) and 0x0202 (JPEGInterchangeFormatLength)
    thumb_off = None
    thumb_len = None
    for o, ents in all_entries:
        for tag, typ, count, val, e in ents:
            if tag == 0x0201:
                thumb_off = val
            if tag == 0x0202:
                thumb_len = val
    if thumb_off is not None and thumb_len is not None and thumb_len > 0 and thumb_off + thumb_len <= len(data):
        jpg = data[thumb_off:thumb_off+thumb_len]
        if jpg[:2] == b'\xff\xd8':
            return [jpg]
    # fallback: search for any embedded JPEG (largest)
    # find all \xff\xd8 ... \xff\xd9
    idx = 0
    jpegs = []
    while True:
        s = data.find(b'\xff\xd8', idx)
        if s == -1:
            break
        e = data.find(b'\xff\xd9', s)
        if e == -1:
            break
        e += 2
        jpegs.append((s, e, e-s))
        idx = e
    if jpegs:
        # pick largest
        jpegs.sort(key=lambda x: x[2], reverse=True)
        # but skip if it's the whole? return largest few
        out = []
        for s,e,l in jpegs[:3]:
            out.append(data[s:e])
        return out
    return []

def main():
    d = sys.argv[1]
    out = sys.argv[2]
    os.makedirs(out, exist_ok=True)
    for f in sorted(glob.glob(os.path.join(d, '*.ARW')) + glob.glob(os.path.join(d, '*.arw'))):
        name = os.path.basename(f)
        thumbs = extract_thumbs(f)
        if thumbs:
            for i, jpg in enumerate(thumbs):
                outpath = os.path.join(out, name.replace('.ARW','.jpg').replace('.arw','.jpg'))
                if i>0:
                    outpath = outpath.replace('.jpg', f'_{i}.jpg')
                open(outpath,'wb').write(jpg)
            print(f"OK {name}: {len(thumbs)} thumb(s), sizes {[len(t) for t in thumbs]}")
        else:
            print(f"NONE {name}")

if __name__ == '__main__':
    main()
