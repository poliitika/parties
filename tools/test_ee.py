import json
import unittest
from datetime import date

from update_ee import FILE, SOURCE


class PartyHistoryTest(unittest.TestCase):
    def setUp(self):
        data = json.loads(FILE.read_text(encoding='utf-8'))
        self.parties = data['parties']
        self.sources = data['sources']
        self.retrieved = date.fromisoformat(data['retrieved_on'])

    def test_registration(self):
        self.assertIn(SOURCE, self.sources)
        self.assertEqual(len(self.sources), len(set(self.sources)))
        for key, row in self.parties.items():
            with self.subTest(party=key):
                url = 'https://ariregister.rik.ee/est/company/' + key.split(':')[-1]
                self.assertIn(row['registry_source'], (url, url + '?active_tab=registry_card'))
                self.assertIn(row['registry_source'], self.sources)
                self.assertEqual(row['status'] == 'deregistered', 'deregistered_on' in row)
                start = date.fromisoformat(row['registered_on'])
                end = date.fromisoformat(row['deregistered_on']) if 'deregistered_on' in row else self.retrieved
                self.assertLessEqual(start, end)
                self.assertLessEqual(end, self.retrieved)
                for flag in row.get('flags', []):
                    self.assertIn(flag['source'], self.sources)

    def test_mergers(self):
        for key, row in self.parties.items():
            if 'merged_into' not in row:
                continue
            with self.subTest(party=key):
                merger = row['merged_into']
                successor = self.parties[merger['party_id']]
                self.assertIn(merger['source'], self.sources)
                seen = {key}
                target = merger['party_id']
                while True:
                    self.assertNotIn(target, seen)
                    seen.add(target)
                    if 'merged_into' not in self.parties[target]:
                        break
                    target = self.parties[target]['merged_into']['party_id']
                if 'effective_on' not in merger:
                    self.assertTrue(any(f.get('field') == 'merged_into' for f in row['flags']))
                    continue
                day = date.fromisoformat(merger['effective_on'])
                self.assertLessEqual(date.fromisoformat(row['registered_on']), day)
                self.assertLessEqual(day, date.fromisoformat(row['deregistered_on']))
                registered = date.fromisoformat(successor['registered_on'])
                if merger['kind'] == 'new_entity':
                    self.assertEqual(registered, day)
                else:
                    self.assertLess(registered, day)
                if 'deregistered_on' in successor:
                    self.assertLess(day, date.fromisoformat(successor['deregistered_on']))
                if 'effective_on' in successor.get('merged_into', {}):
                    self.assertLess(day, date.fromisoformat(successor['merged_into']['effective_on']))

    def test_former_names(self):
        for key, row in self.parties.items():
            start = row['registered_on']
            for previous in row.get('former_names', []):
                self.assertNotEqual(row['name'], previous['name'], key)
                if 'start_date' not in previous:
                    self.assertTrue(any(f.get('field') == 'former_names' for f in row['flags']))
                    continue
                self.assertEqual(previous['start_date'], start, key)
                self.assertLess(start, previous['end_date'], key)
                start = previous['end_date']
                self.assertLessEqual(start, row.get('deregistered_on', self.retrieved.isoformat()), key)
        self.assertIn({'name': 'Eestimaa Rahvaliit', 'start_date': '1999-10-12', 'end_date': '2012-05-15'},
                      self.parties['ee:reg:80040344']['former_names'])
        self.assertEqual([x['name'] for x in self.parties['ee:reg:80243584']['former_names']],
                         ['Erakond Isamaa ja Res Publica Liit'])
