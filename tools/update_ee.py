import json
import re
from datetime import datetime, timezone
from html import unescape
from pathlib import Path
from urllib.request import Request, urlopen

SOURCE = 'https://ariregister.rik.ee/est/political_party'
FILE = Path(__file__).resolve().parents[1] / 'data' / 'ee.json'


def parse(page):
    parties = {}
    for heading, status in [('Registrisse kantud erakonnad', 'registered'),
                            ('Registrist kustutatud erakonnad', 'deregistered')]:
        section = page.split(heading + '</div>')[1].split('</table>', 1)[0]
        body, = re.findall(r'<tbody>(.*?)</tbody>', section, re.S)
        rows = re.findall(r'<tr>(.*?)</tr>', body, re.S)
        if not rows or len(rows) != body.count('<tr') or len(rows) != body.count('</tr>'):
            raise ValueError(f'Unexpected table: {heading}')
        for row in rows:
            (code, name), = re.findall(r'<a href="/est/company/([0-9]{8})">([^<]+)</a>', row)
            key = 'ee:reg:' + code
            name = unescape(name).strip()
            if key in parties or not name or f'>{code}</td>' not in row:
                raise ValueError(f'Invalid or duplicate party: {key}')
            parties[key] = {'name': name, 'status': status}
    return parties


def update(page):
    data = json.loads(FILE.read_text(encoding='utf-8'))
    parties = parse(page)
    if data['country_code'] != 'ee' or SOURCE not in data['sources']:
        raise ValueError('Country or source changed; review the registry manually')
    for key, previous in data['parties'].items():
        if previous.get('historical_only'):
            if key in parties or previous['status'] != 'deregistered':
                raise ValueError(f'Review the historical record for {key}')
            parties[key] = previous
            continue
        if key not in parties:
            raise ValueError(f'Missing directory record: {key}')
        current = parties[key]
        if current['status'] != previous['status'] and 'deregistered_on' in previous:
            raise ValueError(f'Review the deregistration history before reactivating {key}')
        if any(current['name'] == old['name'] for old in previous.get('former_names', [])):
            raise ValueError(f'Review the restored former name of {key}')
        parties[key] = {**previous, **current}
    if parties == data['parties']:
        return
    data.update(parties=parties, retrieved_on=datetime.now(timezone.utc).date().isoformat())
    text = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
    temp = FILE.with_suffix('.tmp')
    temp.write_text(text, encoding='utf-8')
    temp.replace(FILE)


if __name__ == '__main__':
    request = Request(SOURCE, headers={'User-Agent': 'RegistrySnapshot/1.0'})
    with urlopen(request, timeout=30) as response:
        if response.url != SOURCE:
            raise ValueError('Unexpected registry redirect')
        update(response.read().decode('utf-8'))
