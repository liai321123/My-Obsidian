import re, zlib, os, sys, json
from PIL import Image

PDF = r"C:\Users\21522\Downloads\ISO IEC IEEE 29148-2018.pdf"
OUT = r"F:\李爱\_29148\pages"
os.makedirs(OUT, exist_ok=True)

data = open(PDF, "rb").read()

# 1. collect objects
objs = {}
for m in re.finditer(rb"(\d+)\s+(\d+)\s+obj(.*?)endobj", data, re.S):
    objs[int(m.group(1))] = m.group(3)

print("objects:", len(objs))

def get_dict(body):
    i = body.find(b"stream")
    return body if i < 0 else body[:i]

def ref(d, key):
    m = re.search(key + rb"\s+(\d+)\s+\d+\s+R", d)
    return int(m.group(1)) if m else None

# 2. page tree order
kids = None
for num, body in objs.items():
    d = get_dict(body)
    if re.search(rb"/Type\s*/Pages", d) and b"/Kids" in d:
        m = re.search(rb"/Kids\s*\[(.*?)\]", d, re.S)
        if m:
            ks = [int(x) for x in re.findall(rb"(\d+)\s+\d+\s+R", m.group(1))]
            if kids is None or len(ks) > len(kids):
                kids = ks

print("kids:", len(kids) if kids else None)

# flatten one level if kids are page-tree nodes
pages = []
if kids:
    for k in kids:
        d = get_dict(objs.get(k, b""))
        if re.search(rb"/Type\s*/Pages", d):
            m = re.search(rb"/Kids\s*\[(.*?)\]", d, re.S)
            if m:
                pages.extend(int(x) for x in re.findall(rb"(\d+)\s+\d+\s+R", m.group(1)))
        elif re.search(rb"/Type\s*/Page[^s]", d):
            pages.append(k)

print("pages:", len(pages))

manifest = []
for idx, pnum in enumerate(pages, start=1):
    pd = get_dict(objs.get(pnum, b""))
    # find resources xobject refs
    imgrefs = []
    mres = re.search(rb"/XObject\s*<<(.*?)>>", pd, re.S)
    if mres:
        imgrefs = [int(x) for x in re.findall(rb"(\d+)\s+\d+\s+R", mres.group(1))]
    else:
        r = ref(pd, rb"/Resources")
        if r and r in objs:
            mres = re.search(rb"/XObject\s*<<(.*?)>>", objs[r], re.S)
            if mres:
                imgrefs = [int(x) for x in re.findall(rb"(\d+)\s+\d+\s+R", mres.group(1))]
    manifest.append({"page": idx, "pageobj": pnum, "images": imgrefs})

json.dump(manifest, open(r"F:\李爱\_29148\manifest.json", "w"), indent=1)

def parse_image(onum):
    body = objs[onum]
    i = body.find(b"stream")
    d = body[:i]
    m = re.search(rb"/Width\s+(\d+)", d); w = int(m.group(1))
    m = re.search(rb"/Height\s+(\d+)", d); h = int(m.group(1))
    m = re.search(rb"/BitsPerComponent\s+(\d+)", d); bpc = int(m.group(1)) if m else 8
    cs = "Gray"
    if re.search(rb"/DeviceRGB", d): cs = "RGB"
    elif re.search(rb"/DeviceCMYK", d): cs = "CMYK"
    elif re.search(rb"/Indexed", d): cs = "Indexed"
    # stream bytes
    s = i + len(b"stream")
    while body[s:s+1] in (b"\r", b"\n"): s += 1
    e = body.rfind(b"endstream")
    raw = body[s:e]
    m = re.search(rb"/Length\s+(\d+)", d)
    if m and m.group(1) and not m.group(1).startswith(b"/"):
        L = int(m.group(1))
        if L <= len(raw): raw = raw[:L]
    out = raw
    if b"/FlateDecode" in d:
        try: out = zlib.decompress(raw)
        except Exception:
            out = zlib.decompressobj().decompress(raw)
    return w, h, bpc, cs, out

done = 0
for item in manifest:
    if not item["images"]:
        continue
    w, h, bpc, cs, buf = parse_image(item["images"][0])
    mode = "L" if cs == "Gray" else ("RGB" if cs == "RGB" else "L")
    if bpc != 8:
        print("bpc", bpc, "on page", item["page"])
    try:
        im = Image.frombytes(mode, (w, h), buf)
    except Exception as ex:
        print("fail page", item["page"], w, h, cs, ex, len(buf))
        continue
    im = im.convert("L")
    # downscale for readability/size
    maxw = 1600
    if im.width > maxw:
        im = im.resize((maxw, int(im.height * maxw / im.width)), Image.LANCZOS)
    im.save(os.path.join(OUT, "p%03d.png" % item["page"]))
    item["w"], item["h"] = w, h
    done += 1
    if done % 20 == 0:
        print("saved", done, flush=True)

json.dump(manifest, open(r"F:\李爱\_29148\manifest.json", "w"), indent=1)
print("done", done)
