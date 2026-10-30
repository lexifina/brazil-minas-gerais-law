"""Private (not published). Fetches the Constituição and the Leis Complementares of Minas Gerais from the ALMG open-data API.

    python -X utf8 fetch.py [--types LCP] [--limit N]

One process, one request at a time, 1 s between requests (dadosabertos.almg.gov.br; robots.txt allows /api/v2/ without the p=, tp=, ord= parameters).
Cache: .cache/raw/<sha256(url)>, .cache/requests.jsonl. The list of normas is the ALMG sitemap legislacao-mineira_*.xml.gz (in .cache/sitemap/).
"""
import argparse, hashlib, json, os, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
CACHE = HERE / '.cache'
RAW = CACHE / 'raw'
RAW.mkdir(parents=True, exist_ok=True)
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36'
API = 'https://dadosabertos.almg.gov.br/api/v2/legislacao/mineira'
_last = [0.0]


def get(url, delay=1.0):
    p = RAW / hashlib.sha256(url.encode()).hexdigest()
    if p.exists():
        return p.read_bytes()
    if Path(str(p) + '.404').exists():
        return None
    code = ''
    for i in range(5):
        w = delay - (time.time() - _last[0])
        if w > 0:
            time.sleep(w)
        _last[0] = time.time()
        r = subprocess.run(['curl', '-sS', '-L', '--compressed', '-m', '120', '-A', UA, '-o', str(p) + '.tmp',
                            '-w', '%{http_code}', url], capture_output=True)
        code = r.stdout.decode().strip()
        with open(CACHE / 'requests.jsonl', 'a', encoding='utf-8') as f:
            f.write(json.dumps({'url': url, 'status': code, 'at': time.strftime('%Y-%m-%dT%H:%M:%S')}) + '\n')
        if code == '200':
            os.replace(str(p) + '.tmp', p)
            return p.read_bytes()
        if code in ('404', '410'):
            Path(str(p) + '.404').touch()
            return None
        if code in ('403', '429') or code.startswith('5'):
            time.sleep(30 * (i + 1))
        else:
            time.sleep(5 * (i + 1))
    raise RuntimeError(f'{url}: {code}')


def main():
    import gzip, re
    ap = argparse.ArgumentParser()
    ap.add_argument('--types', default='LCP')
    ap.add_argument('--limit', type=int, default=0)
    a = ap.parse_args()
    sm = CACHE / 'sitemap'
    sm.mkdir(exist_ok=True)
    locs = []
    for i in (1, 2, 3):
        p = sm / f'legislacao-mineira_{i}.xml.gz'
        if not p.exists():
            b = get(f'https://www.almg.gov.br/sitemaps/legislacao-mineira_{i}.xml.gz')
            p.write_bytes(b)
        locs += re.findall(r'<loc>([^<]+)</loc>', gzip.decompress(p.read_bytes()).decode('utf-8'))
    want = [('CON', '1989', '1989'), ('ADT', '1989', '1989')]
    for u in locs:
        m = re.match(r'https://www.almg.gov.br/legislacao-mineira/([A-Z]+)/(\d+)/(\d{4})/$', u)
        if m and m.group(1) in a.types.split(','):
            want.append(m.groups())
    if a.limit:
        want = want[:a.limit]
    print(len(want), 'normas', flush=True)
    for n, (t, num, ano) in enumerate(want):
        get(f'{API}/{t}/{num}/{ano}?formato=json')
        if n % 20 == 0:
            print(n, t, num, ano, flush=True)
    (CACHE / f'fetch-done-{a.types}').touch()
    print('done', flush=True)


if __name__ == '__main__':
    sys.exit(main())
