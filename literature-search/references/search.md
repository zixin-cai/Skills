# Worked searches

## Adapting Chinese questions

**How does cold affect fast charging of lithium-ion batteries?** Combine Chinese topic groups “锂离子电池 / 锂电池”, “低温 / 零下” and “快充 / 快速充电”. In a multidisciplinary index try `"lithium-ion" AND ("low temperature" OR subzero) AND ("fast charging" OR "rapid charging")`. If hits often mention `lithium plating`, substitute it for the last group in a separate mechanism search. Keep the original for other mechanisms. Without Boolean support, split queries such as `lithium-ion subzero fast charging` and `lithium-ion low temperature lithium plating`.

**Is shift work associated with sleep quality?** Try this [PubMed](https://pubmed.ncbi.nlm.nih.gov/) query. Check [MeSH](https://www.ncbi.nlm.nih.gov/mesh/) headings and include title and abstract terms for unindexed items. Inspect Search Details and phrase warnings in Advanced. Search sleep duration separately as a distinct outcome.

```text
("Shift Work Schedule"[mh] OR "shift work"[tiab] OR "night shift"[tiab])
AND ("Sleep Quality"[mh] OR "sleep quality"[tiab] OR PSQI[tiab])
```

[Sleep Quality](https://www.ncbi.nlm.nih.gov/mesh/2101150) became a MeSH heading in 2022. For earlier work retain free text and consider pairing `Sleep[mh]` with the [shift work heading](https://www.ncbi.nlm.nih.gov/mesh/2023139), then screen for quality. Inspect abstracts for ambiguous abbreviations. Check [field and phrase rules](https://pubmed.ncbi.nlm.nih.gov/help/) and adapt tags before changing databases.

## Trace citations in both directions

These public GET examples use Piwowar and colleagues' paper on open access.

1. [Resolve the DOI in OpenAlex](https://api.openalex.org/works/https://doi.org/10.7717/peerj.4375) and confirm work ID `W2741809807`. Read cited IDs such as [W1560783210](https://api.openalex.org/works/W1560783210) from `referenced_works`. Check the original bibliography for unmatched references.
2. [Look up citing works](https://api.openalex.org/works?filter=cites:W2741809807&per_page=1). This example requests one record to show direction. Ranking can change. Confirm the seed appears in the returned work's `referenced_works`. One example is [W3137875885](https://api.openalex.org/works/W3137875885) → W2741809807. Similarity recommendations alone establish no citation.
3. For batches start with `cursor=*`, then URL-encode the returned `meta.next_cursor` as the next cursor. Preserve filters and stop on an empty page, absent cursor or agreed limit. Consult [citation links](https://help.openalex.org/data/links/) and [paging](https://help.openalex.org/api/paging/). If [anonymous access](https://help.openalex.org/api/authentication/) is rate-limited, follow the wait instructions or use available paper pages and log gaps.

## Corrections, retractions and versions

- Read `message` in a [Crossref work record](https://api.crossref.org/works/10.7717/peerj.4375). If `relation` includes `is-preprint-of` or `has-preprint`, resolve and check the related DOI. For missing records try DOI resolution, other registries or the publisher. See [versioning](https://www.crossref.org/documentation/principles-practices/best-practices/versioning/).
- In [this original record](https://api.crossref.org/works/10.1016/S0140-6736%2897%2911096-0), `updated-by` includes both a correction and retraction. Check every notice by `type` and date. Verify the original DOI through `update-to` in the [retraction record](https://api.crossref.org/works/10.1016/s0140-6736%2810%2960175-4) and confirm scope in the [publisher notice](https://doi.org/10.1016/S0140-6736%2810%2960175-4).
- Screen using [Crossref updates](https://www.crossref.org/documentation/retrieve-metadata/retraction-watch/) and OpenAlex `is_retracted`. A blank or false flag only establishes that this source raised no alert. If status conflicts, list dated notices and withhold reliance until resolved.
