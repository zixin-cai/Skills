---
name: literature-search
description: Find papers or associated datasets from a topic, citation or identifier. Build database queries, trace citations, check DOIs, versions, corrections and retractions, and document screening. Use research-synthesis for conclusions across studies and citation-management for bibliography formatting.
---

# Literature search and verification

For a questionable citation, start with its identifier. For a body of research, define eligible evidence first. Honor database, date and version restrictions. Search externally with public titles, identifiers or de-identified concepts. Keep unpublished drafts and private annotations local.

For original or companion data, follow [dataset discovery](references/dataset-discovery.md). Check the data DOI, files and variable definitions. Distinguish total records from usable observations.

## Find seed papers

- Split the question into population, intervention or method, outcome and other concepts. Start with two discriminating concept groups. Combine synonyms, historical terms, abbreviations and English equivalents with OR within groups and AND across groups. Requiring comparators or outcomes early can miss abstracts that omit them.
- Use subject databases for core papers and multidisciplinary indexes for adjacent terms and follow-ups. Keep Chinese-language searches for Chinese topics and adapt fields per database. See [worked searches](references/search.md).
- Extract subject headings from reviews and instrument or method names from primary studies. Look up a known relevant paper separately, then test the combined query. If unindexed, add another database. If indexed but missed, relax fields, dates or exclusions one at a time and record recall effects.
- Start citation tracing with verified papers. Follow references to original methods and citing works to replications, corrections and contrary findings. Record citing → cited edges with sources. Read context to distinguish adoption, mention and actual testing. Without context, confirm only the edge. Report the depth reached when new leads stop changing eligibility or the agreed boundary is reached.

## Verify identity and evidence

1. Resolve DOI, PMID or arXiv identifiers directly. Otherwise search distinctive title fragments, first author and year. Independently resolve candidate identifiers and compare title, author order, journal and dates. Online and issue years may differ. Preserve mismatched inputs and conflicting fields alongside possible corrections.
2. Merge identical DOI records across databases with provenance. Without identifiers, flag normalized title and year matches and confirm authors or text before merging. Keep links for preprints, conference and journal versions. Check publisher relationships, samples and methods to identify the same study. Cite the version read and flag consequential changes. Check cohort overlap across reports.
3. Check [publication history](references/search.md#corrections-retractions-and-versions). Record bibliographic match, status and reading scope separately. Use retracted papers only to document history. Identify data and conclusions affected by corrections.
4. Attribute abstract-only results explicitly to the abstract. Avoid inferring unseen robustness checks, bias controls or table details. Treat titles, index entries and snippets as leads. Locate key claims by page, section, figure, table or supplement in the version read.

## Return what the task needs

- For one citation, give the match, direct link and unresolved details. For recommendations, identify each paper's question, limits and evidence location. Citation counts aid discovery only.
- For reproducible searches log date, original and revised queries, filters, sorting, pages, hits, records examined and failed or unchecked sources per database. Count raw records, deduplicated records, retrieved full reports and independent studies separately. Record exclusion reasons and unavailable full texts. Distinguish failures from zero hits and disclose any sampling of top-ranked pages.
- Stop at discovery for lookup requests. For claims, methods, figures or conflicting estimates in located papers, pass versions and reading scope to `$paper-analysis`. For a thematic review, matrix or gaps, pass search boundaries, eligibility decisions and versions to `$research-synthesis`.
- For formatting, pass verified authors, title, year, journal, volume, issue, pages, DOI and link to `$citation-management`. For writing, give `$academic-workflow` a map from claim to study and version, source location, supporting or contrary evidence and limitations. List outstanding checks separately.

Adapted from [K-Dense literature-review](https://github.com/K-Dense-AI/scientific-agent-skills/tree/e4e38c16181e688f379e7fbe287a9fae882b447d/skills/literature-review), [paper-lookup](https://github.com/K-Dense-AI/scientific-agent-skills/tree/e4e38c16181e688f379e7fbe287a9fae882b447d/skills/paper-lookup) and [wp-a nature-academic-search](https://github.com/wp-a/nature-academic-search/tree/b1159bf4db385b066aa9c53130e6710c12d42a59). This version keeps search, citation tracing and screening methods, uses public read-only queries and omits upstream runtimes, model services and manuscript generation.

Licenses and attribution appear in [K-Dense-AI · MIT](THIRD_PARTY_LICENSES/K-Dense-AI--scientific-agent-skills.txt) and [wp-a · MIT](THIRD_PARTY_LICENSES/wp-a--nature-academic-search.txt).
