import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import update_ee as update


PAGE = '''Registrisse kantud erakonnad</div><table><tbody>
<tr><td><a href="/est/company/80000001">A &amp; B</a></td><td>80000001</td></tr>
</tbody></table>Registrist kustutatud erakonnad</div><table><tbody>
<tr><td><a href="/est/company/80000002">C</a></td><td>80000002</td></tr>
</tbody></table>'''


class RegistryTest(unittest.TestCase):
    def test_update(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'ee.json'
            with patch.object(update, 'FILE', path):
                data = {'country_code': 'fi', 'sources': [update.SOURCE], 'parties': {}}
                path.write_text(json.dumps(data))
                with self.assertRaises(ValueError):
                    update.update(PAGE)
                data['country_code'] = 'ee'
                path.write_text(json.dumps(data))
                update.update(PAGE)
                data = json.loads(path.read_text())
                self.assertEqual(data['parties']['ee:reg:80000001']['name'], 'A & B')
                self.assertEqual(data['parties']['ee:reg:80000002']['status'], 'deregistered')
                flags = [{'field': 'name', 'checked_on': '1999-12-01', 'comment': 'Check spelling.',
                          'source': update.SOURCE}]
                former = {'name': 'First name', 'start_date': '1998-05-01', 'end_date': '1998-08-01'}
                history = {'registered_on': '1998-05-01', 'former_names': [former],
                           'registry_source': 'https://example.org/correction'}
                data['parties']['ee:reg:80000001'].update(history, flags=flags)
                deleted = data['parties']['ee:reg:80000002']
                deleted.update(registry_source=update.SOURCE, deregistered_on='1999-01-01', merged_into={
                    'party_id': 'ee:reg:80000001', 'kind': 'absorption',
                    'effective_on': '1998-12-31', 'source': 'https://example.org/correction'})
                historical = dict(deleted, name='Outside the directory', historical_only=True)
                data['parties']['ee:reg:80000003'] = historical
                data['sources'].append('https://example.org/correction')
                data['retrieved_on'] = '2000-01-01'
                original = json.dumps(data)
                path.write_text(original)
                update.update(PAGE)
                for invalid in [PAGE.replace('A &amp; B', 'First name'),
                                PAGE.replace('</tbody>', '<tr><td><a href="/est/company/80000003">D</a></td>'
                                                         '<td>80000003</td></tr></tbody>', 1),
                                PAGE.replace('80000002', '80000000').replace('80000001', '80000002')
                                    .replace('80000000', '80000001'),
                                PAGE.replace('80000002', '80000001'),
                                PAGE.replace('80000002', '80000003'), PAGE.replace('<tr>', '<tr hidden>')]:
                    with self.assertRaises(ValueError):
                        update.update(invalid)
                self.assertEqual(path.read_text(), original)
                update.update(PAGE.replace('A &amp; B', 'A and B'))
                updated = json.loads(path.read_text())
                self.assertEqual(updated['sources'], data['sources'])
                party = updated['parties']['ee:reg:80000001']
                self.assertEqual(party['name'], 'A and B')
                self.assertEqual(party['flags'], flags)
                for field, value in history.items():
                    self.assertEqual(party[field], value)
                self.assertEqual(updated['parties']['ee:reg:80000002'], deleted)
                self.assertEqual(updated['parties']['ee:reg:80000003'], historical)
