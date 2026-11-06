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

## 2026-11-05 20:05 UTC: assembly-runner (gitlaw-scraper-hp-omen, lexifina-75 runner wave; Alan 11-05)
- Owned by scripts/world-law/assembly-runner (claim, REASSIGNED, gpt-workers/hold-repos). One unattended runner for MG/SP/GO/PA,
  one request in flight per host through gitlaw_common/fetch_scheduler; supervisor entry "brazil-assembly" (runners.json).
- Collector: parse.py --only <series> writes the completed parts (new series only; published parts never rewritten) and the
  runner marks each <part>.PUBLISH.pending; review.py (separate process) runs check_letters.py, a slug/law-key collision check,
  a shadow build of the new parts + check.py + audit_push, then writes the hash-bound .PUBLISH. autopush publishes.
- Series: MG lei/ldl/del/dec (30-lei, 32-ldl, 34-del, 40-dec; list = the 10-30 sitemap, kept fixed); SP dl/decreto (35-dl,
  40-decreto; records added to .cache/index-more.jsonl); GO lei/ld/dec (30-lei, 32-ld, 40-decreto; .cache/<series>-index.json);
  PA lei (30-lei; .cache/lei-index.json, a Lei is judged only once every later Lei is retrieved).
- Status: scripts/world-law/assembly-runner/status.json, log runner.log; stop: create assembly-runner/STOP.
- 22:03 UTC: pilot end to end: 30-lei-604 (8 Leis of 2026) reviewed by review.py, .PUBLISH, appended by autopush
  (main 615fc8031->2bf5af2f0, 8 commits, check 0 mismatches over 192 versions). ALMG answers slowly / times out at
  times (host_get throttles it to 10 s); the runner retries and marks a URL .skip after 3 failures.
