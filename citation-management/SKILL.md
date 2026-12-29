---
name: citation-management
description: Convert existing references between bibliography formats, apply APA, MLA, IEEE or a specified Harvard style, parse reference entries, and audit citation keys and missing metadata. Use when the works have already been identified.
---

# Format and audit references

Establish the required style, edition and venue exceptions. Keep raw entries and stable source IDs alongside normalized records. Format in the requested language. Leave unknown facts unresolved. Formatting alone cannot prove that a work exists or supports a claim.

## Choose the input route

- For BibTeX, BibLaTeX or CSL JSON, preserve structured author names, publication type, issue, page range, article number, identifiers and dates. Keep organization names intact. Keep edition, access and publication dates distinct.
- For pasted references, isolate each complete entry before splitting fields. Wrapped lines and initials make punctuation unreliable. Treat a leading bracketed number or parenthesized year as a clue. Mark ambiguous style or authorship for inspection.
- For manuscript citations, map each key to one record. List missing keys, duplicate IDs, uncited works and multiple versions of the same work separately. Keep a preprint and published article distinct until the intended version is clear.

## Convert with local tools

If Pandoc supports the required formats, these examples write to standard output. Inspect the converted records before saving them to a fresh file.

```sh
pandoc --from=biblatex --to=csljson references.bib
pandoc --from=csljson --to=biblatex references.json
```

For a manuscript using Pandoc citation syntax such as `[@river2024]`, use an existing local Citation Style Language file matching the venue. The following command renders cited references in manuscript context.

```sh
pandoc draft.md --citeproc --bibliography=references.json --csl=venue.csl --to=plain
```

If a format reader, style file or citation processor is unavailable, retain the source data and identify the missing capability. Use a verified venue example for manual formatting. Do not claim exact style compliance from a generic author-date template.

## Worked audit

Suppose this fictional record arrived as CSL JSON.

```json
[
  {
    "id": "river2024",
    "type": "article-journal",
    "author": [{"literal": "River Survey Group"}],
    "title": "Seasonal maps of the north basin",
    "container-title": "Field Mapping Notes",
    "issued": {"date-parts": [[2024]]},
    "volume": "8",
    "issue": "2",
    "page": "41-49"
  }
]
```

After conversion, check that the group remains a single literal author, the journal stays distinct from the title and pages remain 41–49. If the output reads “Group, R. S.”, repair the author representation before regenerating. A missing DOI stays absent unless verified separately.

## Final checks

For IEEE, trace numbering from first mention through repeated citations. If the manuscript cites B, A, B in that order, expect 1, 2, 1. For APA and author-date Harvard variants, check same-author same-year suffixes against the final list. For MLA, check the works-cited entry against the name or shortened title used in text. Apply the actual venue rules for ordering, capitalization, italics and punctuation.

Compare record counts and identifiers before and after conversion. Inspect warnings even when a command succeeds. Return the formatted references and a short list of unresolved records keyed to their originals. Keep verification of source identity separate from the formatting report.
