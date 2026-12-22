r"""Fetch Crossref abstracts (where deposited) for selected DOIs. Usage: py -X utf8 scripts\fetch_abstracts.py <out.json>"""
import sys, json, re, time, urllib.request, urllib.parse
UA = "doi-check-script/1.0 (research reference verification)"
SEL = {"R001": "10.1038/nclimate3114", "R002": "10.1002/2016JD025855", "R003": "10.1126/sciadv.aax1396", "R007": "10.1029/2019MS001790",
       "R013": "10.1029/2019JD031672", "R014": "10.1038/s41558-022-01403-8", "R017": "10.1073/pnas.1904955116", "R018": "10.1038/s41558-020-00945-z",
       "R019": "10.1038/s41467-020-18631-1", "R022": "10.1038/s41467-022-31667-9", "R024": "10.1038/s41467-022-28752-4", "R033": "10.1002/2016wr019869",
       "R043": "10.5194/bg-17-1033-2020", "R051": "10.5194/hess-29-1847-2025", "R052": "10.1088/1748-9326/aeabbe", "R097": "10.1016/j.jhydrol.2017.07.038",
       "R106": "10.1029/2021RG000762", "R020": "10.1038/nclimate3029"}
out = {}
for rid, doi in SEL.items():
    req = urllib.request.Request("https://api.crossref.org/works/" + urllib.parse.quote(doi, safe=""), headers={"User-Agent": UA})
    m = json.loads(urllib.request.urlopen(req, timeout=60).read().decode())["message"]
    ab = re.sub(r"<[^>]+>", " ", m.get("abstract", "") or "")
    out[rid] = {"doi": doi, "title": (m.get("title") or [""])[0], "abstract": re.sub(r"\s+", " ", ab).strip(),
                "license": [l.get("URL") for l in m.get("license", [])], "link": [l.get("URL") for l in m.get("link", [])][:2]}
    print(rid, len(out[rid]["abstract"]), flush=True); time.sleep(0.5)
json.dump(out, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
