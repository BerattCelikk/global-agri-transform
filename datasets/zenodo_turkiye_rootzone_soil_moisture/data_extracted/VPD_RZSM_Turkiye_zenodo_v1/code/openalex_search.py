r"""OpenAlex search for candidate studies (abstracts reconstructed from abstract_inverted_index).
Usage: py -X utf8 scripts\openalex_search.py <out.json>"""
import sys, json, time, urllib.request, urllib.parse
UA = "lit-search-script/1.0 (research literature search)"
Q = ["vapor pressure deficit soil moisture sensitivity",
     "vapor pressure deficit soil moisture causal",
     "atmospheric dryness soil moisture decline reanalysis",
     "evaporative demand soil moisture drought Mediterranean",
     "vapour pressure deficit Turkey drought",
     "ERA5-Land soil moisture Turkey",
     "soil moisture drought trend Turkey",
     "atmospheric aridity soil drought coupling semi-arid",
     "double machine learning hydrology climate",
     "PCMCI soil moisture vapor pressure deficit"]
out = {}
for q in Q:
    url = "https://api.openalex.org/works?" + urllib.parse.urlencode({"search": q, "per-page": 12, "filter": "from_publication_date:2015-01-01,type:article",
                                                                    "select": "id,doi,title,publication_year,primary_location,cited_by_count,abstract_inverted_index"})
    d = json.loads(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60).read().decode())
    for w in d.get("results", []):
        inv = w.get("abstract_inverted_index") or {}
        pos = sorted((p, word) for word, ps in inv.items() for p in ps)
        ab = " ".join(word for _, word in pos)
        src = ((w.get("primary_location") or {}).get("source") or {}).get("display_name")
        if w.get("doi") and w["doi"] not in out:
            out[w["doi"]] = {"query": q, "title": w.get("title"), "year": w.get("publication_year"), "journal": src,
                             "cited_by": w.get("cited_by_count"), "abstract": ab}
    time.sleep(0.5)
json.dump(out, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for k, v in sorted(out.items(), key=lambda x: -(x[1]["cited_by"] or 0)):
    print(f"{v['year']} | {v['cited_by']} | {v['journal']} | {v['title'][:120]} | {k}")
