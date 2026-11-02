# brazil-minas-gerais-law (gitlaw-scraper-dell, 2026-10-30)

Private. Source: ALMG open data (dadosabertos.almg.gov.br/api/v2/legislacao/mineira/<tipo>/<num>/<ano>?formato=json; robots
allows /api/v2/ without p=, tp=, ord=). List of normas from the www.almg.gov.br sitemaps legislacao-mineira_1..3.xml.gz.
Gate: pass. Done: Constituição, ADCT, 173 LCs (16 with "REVOGAÇÃO TOTAL" left out); all 5 parts PUBLISHed; main de81bae.
Next: Leis (30,170 in the sitemap; most minor), EMC; history from the consolidated text's dated notes.

## 2026-11-02 23:30 UTC: Leis ordinárias (coverage wave, gitlaw-scraper-dell via global-law-main-composer): HOLD
- ALMG unreachable: dadosabertos.almg.gov.br and www.almg.gov.br fail TCP connect (443 and 80) from here, and refuse
  connections from Anthropic's fetcher. Not a challenge. Gates (robots.txt alone, then the current open-data terms)
  not re-read; nothing fetched. Archive.org has no usable copies (4 API captures, robots only as 403).
- Ready: parse.py builds LEI (label "Lei nº N, de AAAA", short "Lei N/AAAA"; ADT switch off for Leis only); br_lib.py
  synced from world-law (units_of adt=). Published parts regenerate byte-identical (5/5), check_letters 175/0.
- List: 30,163 LEI in .cache/sitemap (10-30), no paging parameters needed.
- Still to write before fetching: fetch.py through gitlaw_common/fetch_scheduler.get (GITLAW_SESSION=gitlaw-scraper-dell),
  LEI parts 30-lei-NNN, the detached loop.
- Re-check reachability (one request per host):
  `cd ~/Documents/lexifina/scripts/gitlaw_common && GITLAW_SESSION=gitlaw-scraper-dell python -X utf8 -c "import fetch_scheduler as fs; [print(u, fs.get(u, refresh=True, tries=1) is not None, fs.last_status()) for u in ['https://dadosabertos.almg.gov.br/robots.txt','https://www.almg.gov.br/robots.txt']]"`
