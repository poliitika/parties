# Correct a party record

Check the legal entity ID in `data/<country_code>.json` against the official register. For Estonia, use the [party directory](https://ariregister.rik.ee/est/political_party), never membership lists. The registration code supplies the ID suffix, the linked organization name supplies `name`, and the directory section determines `status`. A rename does not change the registration code.

A historical party can be absent even from the directory's deleted section. Use `historical_only: true` only for deleted entities independently identified as parties by registry evidence. Use the entity's registered name and deletion status, not a campaign label. The importer retains these records and stops if one reappears. Never use this marker to suppress a missing directory row without review.

For each Estonian entity, check the eight-digit code against the **Üldinfo** section of its HTTPS `registry_source` and include the URL in `sources`. Use *Registreeritud* for `registered_on` and *Kustutatud* for `deregistered_on`. These are register dates, not *Asutatud* (founding), a political decision or the date a ballot label changed. Convert `DD.MM.YYYY` to `YYYY-MM-DD`.

Use *Kehtetud nimed* for `former_names`. Preserve spelling and case, separating names at semicolons. Do not copy electoral alliances, abbreviations, campaign labels or the names of separate predecessor entities into this field. For each former `name`, use the historical registry card linked by `registry_source`. Match *Nimi on* to the numbered entry's *Kinnitatud* date (`start_date`) and *kehtetu alates kandest nr* to the replacement entry (`end_date`, exclusive). Check the new name at that entry. Entry numbers are local to a card: on `80051885`, the original name continued across cards 1 and 2 until card 2, entry 2. A transfer between courts is not itself a rename. Sort verified periods oldest first. Do not assign dates from the order of names in the register. If the boundary is unresolved, omit both dates and flag `former_names`. On a directory change, check the entity page before merging; the scheduled importer only updates `name` and `status` and retains reviewed fields.

For `merged_into`, check the successor's registry card with historical entries shown. Match both codes and read the entry that gives the merger legal effect (*konstitutiivne ühinemiskanne* or the new entity's first registration), not the agreement, party vote or deletion date. An official notice explicitly naming the parties and registration date is also evidence. Include the `source` in `sources`. Only link IDs in this snapshot. Neither a shared name nor simultaneous deletion and registration proves succession. An omitted link does not rule out a merger.

Estonian successor cards: select **Registrikaart** and show historical entries. The entry numbers below refer to the **successor**, not the deleted entity.

| Effective date | Predecessor code(s) | Successor code | Entry |
| --- | --- | --- | --- |
| disputed | 80001924 | 80052459 | 2 |
| 2000-06-05 | 80036868 | 80040344 | 3 |
| disputed | 80056463 | 80040344 | 4 |
| 2003-01-27 | 80010691 | 80040344 | 11 |
| 2006-11-15 | 80039766, 80131035 | 80243584 | 1 |
| 2007-01-05 | 80168417 | 80053370 | 5 |
| 2009-10-08 | 80022725 | 80060022 | 13 |
| 2012-01-12 | 80139628 | 80051885 | 4 |
| 2012-05-08 | 80057600 | 80052459 | 17 |
| 2020-12-08 | 80366548, 80557923 | 80589722 | 1 |
| 2026-09-29 | 80051862 | 80643657 | 9 |

Where the parties are established but their cards contradict one another on timing, omit `effective_on` and add a `merged_into` flag citing the conflicting card. Do not substitute `deregistered_on`.

For example, `80010691` was deleted two days after the merger and `80139628` one day after. The [official notice for 80057600](https://www.ametlikudteadaanded.ee/avalik/teadaanne?teate_number=485429) likewise distinguishes registration from publication.

For Estonia, complete the registry dates for new and newly deleted entities before merging a directory update. A party marked *Likvideerimisel* is in liquidation, not yet deleted. Retain the directory status and flag it for follow-up.

If a question remains, add an entry to the party's optional `flags` array. Use `field` to identify a present field or omit it for the whole record. Include a nonblank English `comment`, the date you checked the evidence (`checked_on`, `YYYY-MM-DD`) and an HTTPS `source`. The importer retains flags by ID even if the register changes. A source refresh is not a review of the question.

Open an issue with the ID and evidence, or commit a fix on a branch and open a pull request. Cite the source and check date. If the importer misreads the register, fix it and add a test rather than relying on a manual edit that will be overwritten. Run `python3 -B -m unittest discover -s tools`. Remove a flag only when resolved and omit an empty `flags` array. Keep other flags and the original snapshot date for note-only changes.

## Licensing

By contributing, you agree to license your original work under [MITNC-1.0](../LICENSE). For third-party material, verify redistribution rights, cite the source and preserve its license and required notices.
