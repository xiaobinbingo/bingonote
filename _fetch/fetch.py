import sys, ssl, re, gzip, zlib, io, os, json
import urllib.request

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pages")
os.makedirs(OUT, exist_ok=True)

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"

def decode(data, ctype):
    m = re.search(r"charset=([\w-]+)", ctype or "", re.I)
    cands = []
    if m:
        cands.append(m.group(1))
    cands += ["utf-8", "gb18030", "big5"]
    for c in cands:
        try:
            t = data.decode(c)
            if t.count("\ufffd") == 0:
                return t
        except Exception:
            continue
    return data.decode("utf-8", "ignore")

def clean(html):
    t = re.sub(r"(?s)<script.*?</script>", " ", html)
    t = re.sub(r"(?s)<style.*?</style>", " ", t)
    t = re.sub(r"(?s)<!--.*?-->", " ", t)
    t = re.sub(r"<br\s*/?>", "\n", t)
    t = re.sub(r"</(p|div|li|h\d|tr)>", "\n", t)
    t = re.sub(r"<[^>]+>", " ", t)
    t = t.replace("&nbsp;", " ").replace("&ldquo;", "“").replace("&rdquo;", "”")
    t = t.replace("&amp;", "&").replace("&quot;", '"').replace("&#160;", " ")
    t = re.sub(r"[ \t\u3000]+", " ", t)
    t = re.sub(r"\n\s*\n+", "\n", t)
    return t.strip()

def fetch(u):
    try:
        req = urllib.request.Request(u, headers={
            "User-Agent": UA,
            "Accept": "text/html,application/xhtml+xml,*/*;q=0.8",
            "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
        })
        with urllib.request.urlopen(req, timeout=30, context=ctx) as r:
            data = r.read()
            enc = r.headers.get("Content-Encoding", "")
            if "gzip" in enc:
                data = gzip.decompress(data)
            elif "deflate" in enc:
                data = zlib.decompress(data, -zlib.MAX_WBITS)
            html = decode(data, r.headers.get("Content-Type", ""))
        return "OK", clean(html)
    except Exception as e:
        return "ERR", "%s: %s" % (type(e).__name__, e)

def main():
    urls = [l.strip() for l in sys.stdin.read().splitlines() if l.strip()]
    for i, u in enumerate(urls):
        st, txt = fetch(u)
        name = "p%02d.txt" % i
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write("URL: " + u + "\nSTATUS: " + st + "\n\n" + txt)
        print("%s\t%s\t%s\t%d" % (name, st, u, len(txt)))

main()
