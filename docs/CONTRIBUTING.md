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

## Põllumeeste kogud

In September 1920 the second nationwide farmers’ congress approved a plan for county representative bodies and a national coordinating body. It also voted to contest the Riigikogu election with its own list. A Ministry of the Interior file documents a local *Põllumeeste Kogu* in Asuküla as early as March 1920. The date of national legal registration remains unverified. [Kaja, 28 September 1920, p. 2](https://dea.digar.ee/?a=is&oid=kaja19200928-1.2.5&type=logicalsectionpdf) · [Postimees, 29 September 1920, p. 2, agenda items 3–4](https://dea.digar.ee/?a=d&d=postimeesew19200929.2.9) · [National Archives, ERA.14.18.19](https://ais.ra.ee/et/description-unit/view?id=110701982714)

On 26 January 1932, the Põllumeeste kogud and Põllumeeste, asunikkude ja väikemaapidajate koondus parliamentary groups announced their merger into one group and their intention to form a common party. The Riigikogu’s historical account confirms that the parties merged before the election. On 19 March, *Maaleht* reported the registration of the joint group’s second Virumaa candidate list. The official returns give the joint electoral group, *Põllumeeste kogud ja põllumeeste, asunikkude ning väikemaapidajate koondus*, **199,035 votes and 42 seats**. [IV Riigikogu, sitting 215, item 7, p. 3688 (PDF p. 20)](https://www.digar.ee/arhiiv/et/download/116171#page=20) · [V Riigikogu, overview](https://www.riigikogu.ee/tutvustus-ja-ajalugu/riigikogu-ajalugu/v-riigikogu-koosseis/#ulevaade) · [Maaleht, 19 March 1932, p. 3](https://dea.digar.ee/?a=is&oid=maalehtpre19320319&type=staticpdf#page=3) · [1932 election report, table 4, p. 51, first row](https://www.digar.ee/viewer/et/nlib-digar:378891/327056/page/41)

*Pärnumaa Teataja* reported that the charter of *Põllumeeste ühing* was registered on 21 January 1932. A link to the united organization in ERA.14.18.272 remains unverified. The Ministry of the Interior file spans 29 February to 19 March 1932 and has no public scan. The united organization’s certified registration date, original registered name and number remain unknown. The strongest register lead is the 1923–1940 register of closed associations, whose pages were unavailable through Saaga. [Pärnumaa Teataja, 5 April 1932, p. 2](https://dea.digar.ee/?a=is&oid=parnumaateataja19320405&type=staticpdf#page=2) · [National Archives, ERA.14.18.272](https://ais.ra.ee/et/description-unit/view?id=110701983301) · [National Archives, ERA.14.2.1375f](https://ais.ra.ee/et/description-unit/view?id=110250419160)

On 18 May 1933, the Riigikogu recorded the formation of a separate Põllumeeste kogud parliamentary group. [V Riigikogu, sitting 58, item 1, p. 727 (viewer p. 619)](https://www.digar.ee/viewer/et/nlib-digar:263423/246567/page/619)

A 12 March 1934 order prohibited privately organized political meetings and processions in areas under emergency rule. Order No. 18 suspended political party activity when published on 25 September 1934. From 20 March 1935, Interior Ministry Order No. 21 kept party activity suspended and allowed meetings to decide on liquidation with police approval. The National Archives catalogues 1939 liquidation files for *Üleriiklik Põllumeeste Esitus* and *Üleriiklik Ühinenud Põllumeeste ja Väikemaapidajate Kogu*. The entries give file date ranges and have no public scans. The effective dates of any dissolutions remain unverified. [Riigi Teataja 1934, No. 22, art. 157, p. 378, § 1](https://dea.digar.ee/?a=d&d=AKriigiteataja19340316.2.4) · [Riigi Teataja 1934, No. 79, art. 657, p. 1354, §§ 2 and 6](https://dea.digar.ee/?a=d&d=AKriigiteataja19340925.2.9) · [Riigi Teataja 1935, No. 21, art. 200, p. 466, §§ 1–2 and 5–6](https://dea.digar.ee/?a=d&d=AKriigiteataja19350308.2.13) · [National Archives, ERA.14.2.1223](https://ais.ra.ee/et/description-unit/view?id=110250416077) · [National Archives, ERA.14.2.1144](https://ais.ra.ee/et/description-unit/view?id=110250415806)

In **Üldinfo**, the e-Business Register gives 12 April 1992 as the founding date and 3 November 1998 as the registration date of entity `80051862`, formerly named *Põllumeeste Kogu*. The shared name and the prewar political and electoral record leave legal succession unverified. Keep the prewar results under `results.other_lists` in `elections` and use `ee:reg:80051862` only for the registered entity. [Estonian e-Business Register, 80051862](https://ariregister.rik.ee/est/company/80051862?active_tab=registry_card)

## Eesti Rahvaerakond

On 30 November 1918, *Postimees* published the programme of Eesti Rahwaerakond, which identified the Democratic and Radical Democratic parties as its constituents. The first congress ended in Tallinn on 3 March 1919. The founding resolution and national registration date remain unverified. Sources checked 22 December 2026. [Postimees, 30 November 1918, p. 3](https://dea.digar.ee/?a=d&d=postimeesew19181130.2.11) · [Tallinna Teataja, 4 March 1919, p. 2](https://dea.digar.ee/?a=d&d=tallinnateataja19190304.2.28)

The National Archives catalogues charter items dated 1922 and an item described as the party's charter and guiding principles dated 1923. The Pärnu branch and Pärnumaa committee have separate registration files dated 6–14 May 1930 and 6 May 1930–13 July 1931. A signed national charter and national registration certificate remain unverified. [National Archives, ERA.4922.1.1](https://ais.ra.ee/et/description-unit/view?id=110700982230) · [EAA.3150.1.412](https://ais.ra.ee/et/description-unit/view?id=200220010283) · [ERA.4399.1.10](https://ais.ra.ee/et/description-unit/view?id=110702947172) · [ERA.3647.1.133](https://ais.ra.ee/et/description-unit/view?id=110701960202) · [ERA.3647.1.132](https://ais.ra.ee/et/description-unit/view?id=110701960198)

Preserve the two electoral entries and their labels in `results.other_lists`.

| Election | People's Party entry | Votes | Seats | Christian entry | Votes | Seats | Sources |
| --- | --- | ---: | ---: | --- | ---: | ---: | --- |
| 1919 Constituent Assembly | Eesti Rahwaerakond | 95,343 | 25 | Kristlik Rahwaerakond | 20,179 | 5 | [May review, protocol 14, col. 491](https://www.digar.ee/viewer/et/nlib-digar:9946/22885/page/4) · [Ballot list order, Sakala, 26 March, p. 3](https://dea.digar.ee/?a=d&d=sakalaew19190326.2.9) · [Riigi Teataja correction, p. 231](https://dea.digar.ee/?a=is&oid=AKriigiteataja19190430&type=staticpdf#page=15) |
| 1920 | Rahvaerakond | 48,972 | 10 | Kristlik rahvaerak. | 35,420 | 7 | [1923 report, table 5, p. 70, columns I](https://www.digar.ee/viewer/et/nlib-digar:378888/327057/page/59) · [1926 report, comparison, p. 10](https://www.digar.ee/viewer/et/nlib-digar:378886/327080/page/12) |
| 1923 | Eesti rahvaerakond | 34,646 | 8 | Kristlik rahvaerakond | 33,700 | 8 | [1923 report, list labels, scan 5](https://www.digar.ee/viewer/et/nlib-digar:378888/327057/page/5) · [25 May allocation, pp. 74–75](https://www.digar.ee/viewer/et/nlib-digar:378888/327057/page/62) |
| 1926 | Eesti rahvaerakond | 38,824 | 8 | Kristlik rahvaerakond | 28,133 | 5 | [1926 report, allocation, p. 20](https://www.digar.ee/viewer/et/nlib-digar:378886/327080/page/19) |
| 1929 | Rahvaerakond | 45,033 | 9 | Kristlik rahvaerakond | 20,863 | 4 | [1929 report, allocation, p. 22](https://www.digar.ee/viewer/et/nlib-digar:378882/327079/page/21) |

For 1919, the 1926 and 1929 comparisons give **94,892** for Rahvaerakond and **20,157** for the Christian entry. The reviewed May counts are higher by **451** and **22** respectively. The gazette corrects Eesti Rahwaerakond's seat count from **31** to **25**. Use the reviewed vote counts and the corrected seat count. [1926 comparison, p. 10](https://www.digar.ee/viewer/et/nlib-digar:378886/327080/page/12) · [1929 comparison, p. 11](https://www.digar.ee/viewer/et/nlib-digar:378882/327079/page/13) · [Riigi Teataja correction, p. 231](https://dea.digar.ee/?a=is&oid=AKriigiteataja19190430&type=staticpdf#page=15)

On 29 October 1931, the Riigikogu recorded the union of the two parliamentary groups. The Rahvaerakond congress that opened on 5 January 1932 endorsed union with the Christian party and separately supported union with Tööerakond, delegating implementation to the central committee. The legal disposition of the constituent parties remains unverified. See [Rahvuslik Keskerakond](#rahvuslik-keskerakond) for the later parliamentary announcement, registration and joint electoral return. [IV Riigikogu, sitting 176, item 2](https://www.digar.ee/arhiiv/et/download/116130#page=1) · [Päevaleht, 6 January 1932, p. 4](https://dea.digar.ee/?a=d&d=paevalehtew19320106.2.17) · [Postimees, 8 January 1932, p. 3](https://dea.digar.ee/?a=d&d=postimeesew19320108.2.21)

## Kristlik Rahvaerakond

Sources checked on 22 December 2026. Contemporary press used the label *Kristlik rahwaerakond* by 26 January 1919 and reported a committee elected at the 17 February organizing meeting. The Tallinn committee announced a congress for 4 March in Tallinn. The 7 March account reports that the congress formed a provisional central committee and decided to stand independently in the Constituent Assembly election. The guide lists the party's 1919–29 returns alongside those of [Eesti Rahvaerakond](#eesti-rahvaerakond). [*Maaliit*, 26 January, PDF p. 1](https://dea.digar.ee/?a=is&oid=maaliit19190126&type=staticpdf#page=1), [20 February, PDF p. 3](https://dea.digar.ee/?a=is&oid=maaliit19190220&type=staticpdf#page=3), [27 February, PDF p. 4](https://dea.digar.ee/?a=is&oid=maaliit19190227&type=staticpdf#page=4), [7 March, PDF p. 3](https://dea.digar.ee/?a=is&oid=maaliit19190307&type=staticpdf#page=3).

The National Archives catalogues a Tallinn 1919 printing titled *Kristliku Rahvaerakonna põhjuskiri*, a separate 1919 file under *Kristliku Rahvaerakonna põhikiri*, and a 1929 print titled *Kristliku rahvaerakonna põhimõtted*. The Ministry of the Interior's political organizations files include *Kristlik Rahvaerakond* with file dates of 20 December 1921–16 January 1922. The charter text, national registration decision and effective date remain unverified. [EAA.1255.1.105](https://ais.ra.ee/et/description-unit/view?id=200220018967), [EAA.3150.1.411](https://ais.ra.ee/et/description-unit/view?id=200220010282), [EAA.1221.1.58](https://ais.ra.ee/et/description-unit/view?id=200220004829), [ERA.14.18.134](https://ais.ra.ee/et/description-unit/view?id=110701982997), [political organizations subseries](https://ais.ra.ee/et/description-unit/view?id=110100615406).

The 29 October 1931 Riigikogu notice records the union of the two parliamentary groups. Kristlik Rahvaerakond held its own congress on 5 January 1932, and the contemporary report on the Eesti Rahvaerakond congress says the Christian congress approved the group union. The original Christian resolution remains unverified. [IV Riigikogu, 29 October 1931, PDF p. 1](https://www.digar.ee/arhiiv/et/download/116130#page=1), [*Waba Maa*, 6 January, PDF p. 3](https://dea.digar.ee/?a=is&oid=wabamaa19320106&type=staticpdf#page=3), [*Postimees*, 8 January, PDF p. 3](https://dea.digar.ee/?a=is&oid=postimeesew19320108&type=staticpdf#page=3).

A public statement printed on 29 January 1932 says Eesti Rahvaerakond, Kristlik Rahvaerakond and Tööerakond had decided to unite under the name [Rahvuslik Keskerakond](#rahvuslik-keskerakond). The printed charter certification records the latter organization's 30 March registration. The legal disposition of Kristlik Rahvaerakond, including any dissolution, change of registered name or legal succession, remains unverified. [*Päevaleht*, 29 January, PDF p. 3](https://dea.digar.ee/?a=is&oid=paevalehtew19320129&type=staticpdf#page=3), [printed charter certification, PDF p. 8](https://www.digar.ee/arhiiv/et/download/111780#page=8).

## Eesti Tööerakond

The provisional committee called the first congress in Tallinn for 30 September 1917. A 1919 notice describes the 17-page publication *Eesti Tööerakonna eeskava, juhtmõtted ja põhjuskiri* and says the congress adopted the documents on 30 September–2 October 1917, as dated in the notice. The full booklet remains unverified. Sources checked 22 December 2026. [Tallinna Teataja, 14 September 1917, p. 3](https://dea.digar.ee/?a=d&d=tallinnateataja19170914.2.54) · [Päevaleht, 4 October 1917, p. 3](https://dea.digar.ee/?a=d&d=paevalehtew19171004.2.14) · [Maaliit, 4 April 1919, p. 2](https://dea.digar.ee/?a=is&oid=maaliit19190404&type=staticpdf#page=2)

The national congress that opened on 8 April 1922 considered charter provisions. The National Archives gives 22 February–7 March 1923 as the date range of an Interior Ministry file on Tööerakond and 7 May 1930 as the file date for Pärnu branch registration. The national party's registration date and number remain unverified. [Postimees, 10 April 1922, p. 3](https://dea.digar.ee/?a=is&oid=postimeesew19220410&type=staticpdf#page=3) · [National Archives, ERA.14.18.407](https://ais.ra.ee/et/description-unit/view?id=110701984174) · [National Archives, ERA.3647.1.152](https://ais.ra.ee/et/description-unit/view?id=110701960260)

On 7 May 1925, the II Riigikogu recorded the union of the Tööerakond and Rahvuslik-Vabameelne Partei parliamentary groups. The official electoral comparison gives the national list label *Tööerakond* in all four elections. Preserve that label in `results.other_lists`. Changes in parliamentary group composition and in the legal organization require separate evidence. [II Riigikogu, sitting 225, item 3(1), PDF p. 1](https://www.digar.ee/arhiiv/et/download/115481#page=1) · [1929 election report, comparison, p. 11](https://www.digar.ee/viewer/et/nlib-digar:378882/327079/page/13)

| Riigikogu election | Votes | Seats | Official return |
| --- | ---: | ---: | --- |
| 1920 | 99,030 | 22 | [1923 report, table 5, p. 70, columns I](https://www.digar.ee/viewer/et/nlib-digar:378888/327057/page/59) · [1926 report, comparison, p. 10](https://www.digar.ee/viewer/et/nlib-digar:378886/327080/page/12) |
| 1923 | 51,674 | 12 | [1923 report, 25 May allocation, pp. 74–75](https://www.digar.ee/viewer/et/nlib-digar:378888/327057/page/62) |
| 1926 | 64,648 | 13 | [1926 report, allocation, p. 20](https://www.digar.ee/viewer/et/nlib-digar:378886/327080/page/19) |
| 1929 | 51,527 | 10 | [1929 report, allocation, p. 22](https://www.digar.ee/viewer/et/nlib-digar:378882/327079/page/21) |

On 17 January 1932, the Tööerakond congress supported union and entrusted its central committee with the next steps. What happened to Eesti Tööerakond as a legal entity remains unverified. See [Rahvuslik Keskerakond](#rahvuslik-keskerakond) for the 29 January parliamentary announcement and the 30 March registration of the new party. [Postimees, 19 January 1932, p. 3](https://dea.digar.ee/?a=d&d=postimeesew19320119.2.24)

## Rahvuslik Keskerakond

The Eesti Rahvaerakond and Kristlik Rahvaerakond parliamentary groups announced their merger on 29 October 1931. On 29 January 1932, the united group and Eesti Tööerakond announced a single parliamentary group under the Rahvuslik Keskerakond name. The property owners' group joined on 5 February. Its organization subsequently approved a joint election campaign. The parliamentary announcements date changes in parliamentary groups. [IV Riigikogu, sitting 176, item 2](https://www.digar.ee/arhiiv/et/download/116130#page=1) · [Sitting 216, item 4](https://www.digar.ee/arhiiv/et/download/116172#page=1) · [Sitting 218, item 3](https://www.digar.ee/arhiiv/et/download/116174#page=1) · [Postimees, 19 February 1932, p. 1](https://dea.digar.ee/?a=d&d=postimeesew19320219.2.13)

The ministry's certification in the printed charter records entry of Rahvuslik Keskerakond in the register of associations on 30 March 1932 under no. 3345. The first national party conference opened on 22 April. The 21–23 May election returns give the joint group 110,662 votes and 23 seats. Use the contemporary electoral label in `results.other_lists`. The historical registration number has no verified link to a modern registry ID. The exact date of a formal merger congress and the legal fate of each constituent organization remain unverified. [Charter certification, PDF p. 8](https://www.digar.ee/arhiiv/et/download/111780#page=8) · [National Archives, ERA.14.18.290](https://ais.ra.ee/et/description-unit/view?id=110701983339) · [Päevaleht, 23 April 1932, p. 3](https://dea.digar.ee/?a=d&d=paevalehtew19320423.2.14) · [1932 report, table 4, p. 51](https://www.digar.ee/viewer/et/nlib-digar:378891/327056/page/41)

## Eesti Sotsialistlik Tööliste Partei

At congresses in Tallinn on 9–10 April 1925, Eesti Sotsiaaldemokraatlik Tööliste Partei and Iseseisev Sotsialistlik Tööliste Partei agreed to unite as Eesti Sotsialistlik Tööliste Partei. The National Archives catalogues the resulting party's programme, charter and registration papers under 1925. The legal registration date and the legal fate of the constituent organizations remain unverified. [Kaja, 11 April 1925, PDF p. 3](https://dea.digar.ee/?a=is&oid=kaja19250411-1&type=staticpdf#page=3) · [Ühendus, 18 April 1925, p. 1](https://dea.digar.ee/?a=is&oid=uhendus19250418&type=staticpdf#page=1) · [National Archives, ERA.87.1.3](https://ais.ra.ee/et/description-unit/view?id=110704509374)

On 4 June 1925, the two parliamentary groups announced their union as the *Eesti sotsialistliku tööliste partei Riigikogu rühm*. Their notice cites resolutions passed at group meetings in May. [II Riigikogu, sitting 236, item 2, p. 903 (PDF p. 2)](https://www.digar.ee/arhiiv/et/download/115492#page=2)

The official report for the 15–17 May 1926 election lists *Eesti sotsialistlik tööliste partei* with 119,914 votes and 24 seats. It lists *Eesti tööliste partei* separately. Keep the report's label in `results.other_lists`. [1926 election report, p. 20](https://www.digar.ee/viewer/et/nlib-digar:378886/327080/page/19)

## Licensing

By contributing, you agree to license your original work under [MITNC-1.0](../LICENSE). For third-party material, verify redistribution rights, cite the source and preserve its license and required notices.
