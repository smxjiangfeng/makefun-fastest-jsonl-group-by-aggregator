import os, sys

def main():
    inp = "/input"
    names = os.listdir(inp)
    if not names:
        return
    src = os.path.join(inp, names[0])
    out_id = names[0][:-3] if names[0].endswith(".in") else names[0]
    with open(src, "rb") as f:
        data = f.read()
    agg = {}
    PK = b',"status":"ok"'
    for line in data.split(b"\n"):
        if not line:
            continue
        p = line.find(PK)
        if p < 0:
            continue
        # exact status == ok: char right after "ok" must be a quote
        q = p + 11
        if line[q:q + 2] != b"ok":
            continue
        r = q + 2
        if r >= len(line) or line[r] != 0x22:
            continue
        cat = line[13:p-1]
        a = line.find(b'"amount":', r)
        s = a + 9
        e = line.find(b"}", s)
        amt = line[s:e]
        dot = amt.find(b".")
        if dot < 0:
            cents = int(amt) * 100
        else:
            frac = amt[dot + 1:]
            cents = int(amt[:dot]) * 100
            if len(frac) == 1:
                cents += int(frac) * 10
            elif len(frac) == 2:
                cents += int(frac)
            else:
                cents += int(frac[:2])
        v = agg.get(cat)
        if v is None:
            agg[cat] = [1, cents]
        else:
            v[0] += 1
            v[1] += cents
    out = []
    for cat in sorted(agg):
        c, cs = agg[cat]
        out.append(cat + b" " + str(c).encode() + b" " +
                   (str(cs // 100) + "." + str(cs % 100).zfill(2)).encode())
    body = b"\n".join(out) + (b"\n" if out else b"")
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", out_id + ".out"), "wb") as f:
        f.write(body)

main()
