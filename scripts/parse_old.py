"""Parse old (2023, WordPress) archived sheet page -> list of rows with article/gfg/leetcode/video links."""
import html, re
from html.parser import HTMLParser

ARCHIVE = re.compile(r'^https?://web\.archive\.org/web/[^/]+/')

def clean(u):
    return ARCHIVE.sub("", html.unescape(u or "")).strip()

class P(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows, self.headers, self.row, self.cell = [], [], None, None
        self.in_th_hdr = False
    def handle_starttag(self, tag, a):
        a = dict(a)
        if tag == "table":
            self.headers = []
        elif tag == "tr":
            self.row = []
        elif tag in ("td", "th") and self.row is not None:
            self.cell = {"text": "", "href": None}
        elif tag == "a" and self.cell is not None and self.cell["href"] is None:
            self.cell["href"] = a.get("href")
        elif tag == "input" and self.cell is not None:
            self.cell["cb"] = a.get("id")
    def handle_data(self, d):
        if self.cell is not None:
            self.cell["text"] += d
    def handle_endtag(self, tag):
        if tag in ("td", "th") and self.cell is not None:
            self.row.append(self.cell); self.cell = None
        elif tag == "tr" and self.row is not None:
            r, self.row = self.row, None
            if r and not r[0].get("cb") and any(c["text"].strip() for c in r):
                self.headers = [c["text"].strip().lower() for c in r]
            elif r and r[0].get("cb") and self.headers:
                d = {}
                for h, c in zip(self.headers, r):
                    if "article" in h:
                        d["name"] = " ".join(c["text"].split()); d["article"] = clean(c["href"])
                    elif h == "gfg": d["gfg"] = clean(c["href"])
                    elif h == "leetcode": d["leetcode"] = clean(c["href"])
                    elif h in ("solution", "video"): d["youtube"] = clean(c["href"])
                self.rows.append(d)

def parse(path):
    p = P(); p.feed(open(path, encoding="utf-8").read())
    return p.rows

if __name__ == "__main__":
    import sys, json
    rows = parse(sys.argv[1])
    print(len(rows), sum(1 for r in rows if r.get("gfg")))
    print(json.dumps(rows[10:13], indent=1))
