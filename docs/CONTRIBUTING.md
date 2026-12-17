# Correct a party record

Check the legal entity ID in `data/<country_code>.json` against the official register. For Estonia, use the [party directory](https://ariregister.rik.ee/est/political_party), never membership lists. The registration code supplies the ID suffix, the linked organization name supplies `name`, and the directory section determines `status`. A rename does not change the registration code.

If a question remains, add an entry to the party's optional `flags` array. Use `field: "name"` or `field: "status"`, or omit `field` for the whole record. Include a nonblank English `comment`, the date you checked the evidence (`checked_on`, `YYYY-MM-DD`) and an HTTPS `source`. The importer retains flags by ID even if the register changes. A source refresh is not a review of the question.

Open an issue with the ID and evidence, or commit a fix on a branch and open a pull request. Cite the source and check date. If the importer misreads the register, fix it and add a test rather than relying on a manual edit that will be overwritten. Run `python3 -B -m unittest discover -s tools`. Remove a flag only when resolved and omit an empty `flags` array. Keep other flags and the original snapshot date for note-only changes.
