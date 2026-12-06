"""Build data.js from archived sheet pages.

Usage: python3 scripts/extract.py NEW_PAGE.html [OLD_PAGE.html] data.js

NEW_PAGE: 2025 Next.js version (topics, problems, video/leetcode/article links).
OLD_PAGE: 2023 WordPress version; used only to add GfG links. Its bit.ly links are
resolved through scripts/bitly_resolved.json.
"""
import json, os, re, sys
from urllib.parse import urlsplit, urlunsplit

HERE = os.path.dirname(os.path.abspath(__file__))
ARCHIVE = re.compile(r'^https?://web\.archive\.org/web/[^/]+/')

def clean(u):
    return ARCHIVE.sub("", u) if isinstance(u, str) else u

def load_new(path):
    html = open(path, encoding="utf-8").read()
    chunks = re.findall(r'self\.__next_f\.push\(\[1,("(?:[^"\\]|\\.)*")\]\)', html)
    blob = "".join(json.loads(c) for c in chunks)
    i = blob.index('"sections":') + len('"sections":')
    return json.JSONDecoder().raw_decode(blob, i)[0]

def norm_url(u):
    if not u:
        return ""
    p = urlsplit(u.lower())
    return (p.netloc.replace("www.", "") + p.path).rstrip("/")

def norm_name(s):
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())

def gfg_clean(u):
    """Strip tracking params; practice.geeksforgeeks.org now lives at www.geeksforgeeks.org."""
    p = urlsplit(u)
    host = "www.geeksforgeeks.org" if "geeksforgeeks" in p.netloc else p.netloc
    return urlunsplit(("https", host, p.path, "", ""))

def gfg_index(old_path):
    sys.path.insert(0, HERE)
    from parse_old import parse
    bitly = json.load(open(os.path.join(HERE, "bitly_resolved.json")))
    by_article, by_lc, by_name = {}, {}, {}
    for r in parse(old_path):
        g = r.get("gfg")
        if not g:
            continue
        g = bitly.get(g, g)
        if "geeksforgeeks" not in g:
            continue
        g = gfg_clean(g)
        if r.get("article"): by_article.setdefault(norm_url(r["article"]), g)
        if r.get("leetcode"): by_lc.setdefault(norm_url(r["leetcode"]), g)
        if r.get("name"): by_name.setdefault(norm_name(r["name"]), g)
    return by_article, by_lc, by_name

def main():
    args = sys.argv[1:]
    new_path, out_path = args[0], args[-1]
    old_path = args[1] if len(args) == 3 else None
    idx = gfg_index(old_path) if old_path else None

    KEYS = ["youtube", "leetcode", "article"]
    out, unmatched = [], []
    for s in load_new(new_path):
        subs = []
        for sc in s["subcategories"]:
            probs = []
            for p in sc["problems"]:
                q = {"id": p["problem_id"], "name": p["problem_name"], "diff": p.get("difficulty")}
                for k in KEYS:
                    if p.get(k):
                        q[k] = clean(p[k])
                if idx:
                    a, l, n = idx
                    g = (a.get(norm_url(q.get("article"))) or l.get(norm_url(q.get("leetcode")))
                         or n.get(norm_name(q["name"])))
                    if g:
                        q["gfg"] = g
                    else:
                        unmatched.append(q["name"])
                probs.append(q)
            subs.append({"name": sc["subcategory_name"], "problems": probs})
        out.append({"name": s["category_name"], "subs": subs})

    open(out_path, "w").write("window.SHEET = " + json.dumps(out, indent=1) + ";\n")
    allp = [p for t in out for s in t["subs"] for p in s["problems"]]
    print(f"{len(out)} topics, {sum(len(t['subs']) for t in out)} subtopics, {len(allp)} problems")
    for k in KEYS + ["gfg"]:
        print(f"  {k}: {sum(1 for p in allp if p.get(k))}")
    print(f"  no practice link (lc/gfg): {sum(1 for p in allp if not p.get('leetcode') and not p.get('gfg'))}")

if __name__ == "__main__":
    main()
