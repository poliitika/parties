# Correct a party record

Check the legal entity ID in `data/<country_code>.json` against the official register. For Estonia, use the [party directory](https://ariregister.rik.ee/est/political_party), never membership lists. The registration code supplies the ID suffix, the linked organization name supplies `name`, and the directory section determines `status`. A rename does not change the registration code.

For each Estonian entity, check the eight-digit code against the **Üldinfo** section of its HTTPS `registry_source` and include the URL in `sources`. Use *Registreeritud* for `registered_on` and *Kustutatud* for `deregistered_on`. These are register dates, not *Asutatud* (founding), a political decision or the date a ballot label changed. Convert `DD.MM.YYYY` to `YYYY-MM-DD`.

Use *Kehtetud nimed* for `former_names`. Preserve spelling and case, separating names at semicolons. Do not copy electoral alliances, abbreviations, campaign labels or the names of separate predecessor entities into this field. Do not assign dates from the order of the names. Omit unverified or unavailable fields. On a directory change, check the entity page before merging; the scheduled importer only updates `name` and `status` and retains reviewed fields.

For Estonia, complete the registry dates for new and newly deleted entities before merging a directory update. A party marked *Likvideerimisel* is in liquidation, not yet deleted. Retain the directory status and flag it for follow-up.

If a question remains, add an entry to the party's optional `flags` array. Use `field` to identify a present field or omit it for the whole record. Include a nonblank English `comment`, the date you checked the evidence (`checked_on`, `YYYY-MM-DD`) and an HTTPS `source`. The importer retains flags by ID even if the register changes. A source refresh is not a review of the question.

Open an issue with the ID and evidence, or commit a fix on a branch and open a pull request. Cite the source and check date. If the importer misreads the register, fix it and add a test rather than relying on a manual edit that will be overwritten. Run `python3 -B -m unittest discover -s tools`. Remove a flag only when resolved and omit an empty `flags` array. Keep other flags and the original snapshot date for note-only changes.
