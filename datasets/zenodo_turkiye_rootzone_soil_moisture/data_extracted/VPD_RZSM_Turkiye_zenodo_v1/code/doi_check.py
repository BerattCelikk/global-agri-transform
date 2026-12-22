r"""Verify DOIs against Crossref (api.crossref.org/works/<doi>). Generic User-Agent, ~2 requests/s.
Usage: py scripts\doi_check.py <list.txt> <out.csv>   (list lines: id;doi;year;title start)
"""
import sys, csv, json, re, time, unicodedata, urllib.request, urllib.parse, urllib.error

UA = "doi-check-script/1.0 (research reference verification)"


def norm(s):
    s = re.sub(r"[‐-―−]", "-", s or "")      # Unicode hyphens/dashes -> ASCII hyphen
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def year_of(m):
    for k in ["published-print", "issued", "published-online", "published"]:
        dp = (m.get(k) or {}).get("date-parts")
        if dp and dp[0] and dp[0][0]:
            return dp[0][0]
    return None


def years_all(m):
    ys = set()
    for k in ["published-print", "issued", "published-online", "published"]:
        dp = (m.get(k) or {}).get("date-parts")
        if dp and dp[0] and dp[0][0]:
            ys.add(dp[0][0])
    return ys


rows = []
for line in open(sys.argv[1], encoding="utf-8"):
    line = line.strip()
    if not line:
        continue
    rid, doi, yr, tstart = line.split(";", 3) if line.count(";") >= 3 else (line, "", "", "")
    # DOI N03 contains ';' inside: rebuild from the right
    parts = line.split(";")
    rid, yr, tstart = parts[0], parts[-2], parts[-1]
    doi = ";".join(parts[1:-2])
    url = "https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="")
    rec = {"id": rid, "doi": doi, "expected_year": yr, "expected_title_start": tstart}
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                m = json.loads(r.read().decode())["message"]
            rec["status"] = 200
            break
        except urllib.error.HTTPError as e:
            rec["status"] = e.code; m = None
            if e.code != 429:
                break
            time.sleep(5)
        except Exception as e:
            rec["status"] = f"error {type(e).__name__}"; m = None
            time.sleep(3)
    if m:
        title = (m.get("title") or [""])[0]
        sub = (m.get("subtitle") or [""])
        authors = m.get("author") or []
        rec.update({"crossref_title": title, "crossref_subtitle": sub[0] if sub else "",
                    "first_author": (authors[0].get("family") or authors[0].get("name", "")) if authors else "",
                    "all_authors": "; ".join((a.get("family") or a.get("name", "")) for a in authors),
                    "year": year_of(m), "years_all": ",".join(str(y) for y in sorted(years_all(m))),
                    "container": (m.get("container-title") or [""])[0], "volume": m.get("volume", ""),
                    "issue": m.get("issue", ""), "pages": m.get("page", m.get("article-number", "")), "type": m.get("type", "")})
        t_ok = norm(title).startswith(norm(tstart)) or norm(tstart) in norm(title + " " + rec["crossref_subtitle"])
        y_ok = str(yr) in rec["years_all"].split(",")
        rec["title_match"] = "Y" if t_ok else "N"; rec["year_match"] = "Y" if y_ok else "N"
        rec["match"] = "Y" if (t_ok and y_ok) else "N"
    else:
        rec["match"] = "N"
    rows.append(rec)
    print(rid, rec.get("status"), rec.get("match"), flush=True)
    time.sleep(0.5)

keys = ["id", "doi", "status", "match", "title_match", "year_match", "expected_year", "year", "years_all", "expected_title_start",
        "crossref_title", "crossref_subtitle", "first_author", "all_authors", "container", "volume", "issue", "pages", "type"]
with open(sys.argv[2], "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=keys, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
