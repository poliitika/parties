# Use parties in production

**Quick start:** from this repository's root, try any example below with `data/ee.json`. Expected output: `Eesti Reformierakond`.

## Pin a country snapshot

Use one [release](https://github.com/poliitika/parties/releases) per repository, not per country. Download the `ee.json` asset during your Linux build. Pin the version and the reviewed digest from `SHA256SUMS` together in your app. Never use `main` or `latest` in a production build.

```sh
set -eu
version=v0.1.0
sha256=e37d7896963d2c0d23f2615d03b974e66bc9280549163163a8f4eac4711309d9
url="https://github.com/poliitika/parties/releases/download/$version/ee.json"
mkdir -p data
tmp=$(mktemp data/ee.json.XXXXXX)
trap 'rm -f "$tmp"' EXIT
curl -fsSL --max-time 60 "$url" -o "$tmp"
printf '%s  %s\n' "$sha256" "$tmp" | sha256sum -c -
chmod 644 "$tmp"
mv "$tmp" data/ee.json
```

Check the terms of the pinned version before redistribution. Ship the verified file and its required license and attribution notices with the application. Read it locally from the app root:

### PHP 7.3+

```php
<?php
$data = json_decode(file_get_contents('data/ee.json'), true, 512, JSON_THROW_ON_ERROR);
echo $data['parties']['ee:reg:80043147']['name'], PHP_EOL;
```

### JavaScript (Node.js, CommonJS)

```js
const data = require('./data/ee.json');
console.log(data.parties['ee:reg:80043147'].name);
```

### Python 3

```python
import json
from pathlib import Path

data = json.loads(Path('data/ee.json').read_text(encoding='utf-8'))
print(data['parties']['ee:reg:80043147']['name'])
```

The published `v0.1.0` pin above provides `name` and `status`. Historical fields in the working snapshot are not part of that release. Keep the existing pin until a newer release and its digest have been reviewed.

### Look up a merger in the working snapshot (Node.js)

```js
const { parties } = require('./data/ee.json');
const merger = parties['ee:reg:80039766'].merged_into;
if (merger) console.log(merger.effective_on ?? 'undated', merger.party_id, parties[merger.party_id].name);
```

This prints `2006-11-15 ee:reg:80243584 ISAMAA Erakond`. The name is the successor's **snapshot** name, not its name on the merger date. Keep the original party ID when displaying past election results.

### Find a verified former name (Python)

```python
import json
from pathlib import Path

parties = json.loads(Path('data/ee.json').read_text(encoding='utf-8'))['parties']
day = '2011-03-06'
former = parties['ee:reg:80040344'].get('former_names', [])
print(next((n['name'] for n in former if 'start_date' in n and n['start_date'] <= day < n['end_date']), None))
```

This prints `Eestimaa Rahvaliit`. No match means there is no verified **former** name for that date. Do not assume the current name was in use.

## Upgrades

Check the [version policy](https://github.com/poliitika/.github/blob/main/docs/RELEASES.md) and changed country codes. A release changing only another country needs no update here. To upgrade, review the matching schema and `flags`, change the pin and checksum, then test and deploy. Roll back by restoring both pins.
