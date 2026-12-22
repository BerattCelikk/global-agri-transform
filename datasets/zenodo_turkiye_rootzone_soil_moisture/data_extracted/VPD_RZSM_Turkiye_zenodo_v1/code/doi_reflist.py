r"""Format a compact reference list from Crossref for the DOIs in a list file.
Usage: py -X utf8 scripts\doi_reflist.py <list.txt> <out.txt>
"""
import sys, json, re, time, urllib.request, urllib.parse

UA = "doi-check-script/1.0 (research reference verification)"


def initials(given):
    parts = re.split(r"[\s\-]+", (given or "").strip())
    return "".join(p[0] + "." for p in parts if p)


def year(m, keys):
    for k in keys:
        dp = (m.get(k) or {}).get("date-parts")
        if dp and dp[0] and dp[0][0]:
            return dp[0][0]
    return None


out = []
for line in open(sys.argv[1], encoding="utf-8"):
    line = line.strip()
    if not line:
        continue
    p = line.split(";"); rid = p[0]; doi = ";".join(p[1:-2])
    req = urllib.request.Request("https://api.crossref.org/works/" + urllib.parse.quote(doi, safe=""), headers={"User-Agent": UA})
    m = json.loads(urllib.request.urlopen(req, timeout=60).read().decode())["message"]
    au = m.get("author") or []
    names = [(a.get("family") or a.get("name", "")) + (", " + initials(a.get("given")) if a.get("given") else "") for a in au]
    if not names:
        ed = m.get("editor") or []
        names = [(a.get("family") or "") + (", " + initials(a.get("given")) if a.get("given") else "") + " (ed.)" for a in ed]
    auth = "; ".join(names[:4]) + ("; et al." if len(names) > 4 else "")
    y_print = year(m, ["published-print"]); y_issued = year(m, ["issued"])
    y = y_print or y_issued
    title = (m.get("title") or [""])[0]
    if m.get("subtitle"):
        title += ": " + m["subtitle"][0]
    title = re.sub(r"<[^>]+>", "", title).replace("‐", "-")
    cont = (m.get("container-title") or [m.get("publisher", "")])[0]
    vol = m.get("volume", ""); iss = m.get("issue", "")
    vi = f"{vol}({iss})" if vol and iss else vol
    pages = m.get("page") or m.get("article-number") or ""
    fam = (au[0].get("family") if au else (names[0] if names else "")) or ""
    out.append((fam.lower(), rid, f"{rid} | {auth} | {y} | {title} | {cont} | {vi} | {pages} | {m.get('type','')} | doi:{doi}"
                + (f" | issued {y_issued}, print {y_print}" if y_print and y_issued and y_print != y_issued else "")))
    time.sleep(0.5)
out.sort()
open(sys.argv[2], "w", encoding="utf-8").write("\n".join(o[2] for o in out) + "\n")
print(len(out))
