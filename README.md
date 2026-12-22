# Political parties

[Production setup and examples: PHP · Node.js · Python](docs/USAGE.md)

One UTF-8 snapshot per country: `data/<country_code>.json`. Read `parties` as a map from legal entity ID to official `name` and registration `status`. A name change does not change the ID. A historical name, a legal merger and political continuity are different claims. The snapshot does not establish individual membership.

## Estonia (`ee`)

[Data](data/ee.json) · [JSON Schema](parties.schema.json) · [Estonian e-Business Register](https://ariregister.rik.ee/est/political_party)

`ee:reg:80043147` identifies Eesti Reformierakond. Preserve all eight digits of the registration code as text. `registered` and `deregistered` follow the directory sections on the snapshot date, except for records marked `historical_only: true`. These are deleted entities verified from registry cards but absent from the directory. Neither source guarantees complete historical coverage.

## Registry history

When available, `registry_source` links to the entity record. `registered_on` and `deregistered_on` are dates in the legal register, not founding dates or the duration of a political movement. `former_names` lists objects with a `name` recorded for the **same registration code**. Where verified, `start_date` is inclusive and `end_date` is the first day of the replacement name. Dated periods are ordered oldest first. An undated name is not a date range. Never select a ballot label by array position or match a party solely by name. Missing history means unverified here, not that no earlier name or predecessor existed.

The 2026-12-21 Estonian snapshot covers 31 directory entries and 3 historical predecessors: 34 registration dates, 21 deletion dates and 27 former names across 18 entities. Of these names, 26 have verified date ranges. Of 13 successor links, 11 have verified effective dates. The other two carry flags instead of disputed dates. Some entities began as associations before becoming parties. `registered` does not mean politically active: an entity in liquidation can still be in the directory's registered section.

`merged_into` links a deregistered predecessor to its immediate legal successor (`party_id`). `kind` distinguishes an `absorption` into an existing entity from a merger forming a `new_entity`. `effective_on` is the legally effective date, which can differ from `deregistered_on`. `source` links to the evidence. Two predecessors can share a successor and date. Do not replace historical party IDs with successor IDs.

[Prewar history of Põllumeeste kogud](docs/CONTRIBUTING.md#põllumeeste-kogud) · [Rahvuslik Keskerakond](docs/CONTRIBUTING.md#rahvuslik-keskerakond) · [Eesti Sotsialistlik Tööliste Partei](docs/CONTRIBUTING.md#eesti-sotsialistlik-tööliste-partei)

## Updating Estonia

Run `python3 -B -m unittest discover -s tools` and `python3 -I tools/update_ee.py` from the repository root. The importer reads only the party directory, never party membership lists. It stops if an existing ID disappears. An unchanged snapshot retains its original retrieval date.

[GitHub Actions](.github/workflows/update-ee.yml) checks the source on Mondays at 05:17 UTC or on manual dispatch. Changes are proposed for review on `update/ee`, never merged automatically. Reserve this branch for automation. The repository must allow GitHub Actions to create pull requests. Scheduled runs in public repositories can be disabled after 60 days of inactivity.

## Corrections

Optional `flags` describe open questions, not confirmed errors. [Report an issue, add a flag or submit a correction](docs/CONTRIBUTING.md).

## License

[![License: MITNC-1.0](https://img.shields.io/badge/license-MITNC--1.0-blue)](LICENSE)

The [MIT + NO CLAUDE License](LICENSE) covers original contributions to this repository, including the selection and arrangement of data where protected. It does not restrict reuse of public-domain facts or change the terms of third-party material. See `sources` in each country file for the original sources.
