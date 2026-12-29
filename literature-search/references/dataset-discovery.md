# From a paper to usable measurements

Define the question, observations, timing, quantity and units. For example, which public records allow comparison of 28-day compressive strength across concrete mixes? Reproduction also requires the original version, sample and split.

## Follow identifiers to files

1. Check data availability statements, appendices and references. Record the article DOI separately from a dataset DOI or repository ID. With only an article DOI, search related identifiers in repositories and expand versions. Under [DataCite relations](https://datacite-metadata-schema.readthedocs.io/en/4.7/appendices/appendix-1/relationType/), `IsSupplementTo` from dataset A to paper B means A supplements B. `IsCitedBy` establishes only that B cites A. Check methods to identify observations actually used.
2. Without an identifier combine public author, material and measurement terms, such as `Yeh concrete compressive strength`. Search repositories first and cross-check by article title. Separate data, software and papers by resource type. Log versions searched.
3. [Zenodo versions](https://help.zenodo.org/docs/deposit/manage-versions/) have individual identifiers. A series DOI may open the latest version. Compare the citation, release notes, filenames and published checksums. Flag changed units or removed duplicates. If an older version is unavailable, assess the newer version for independent use and mark the original version unconfirmed. Note uninspected archive contents.

## Read the public dictionary

The [1998 Yeh paper](https://doi.org/10.1016/S0008-8846%2898%2900165-3) is the introductory paper listed in the [UCI record](https://archive.ics.uci.edu/dataset/165/concrete+compressive+strength). The data DOI is [10.24432/C5PK67](https://doi.org/10.24432/C5PK67). The page lists `Concrete_Data.xls` and `Concrete_Readme.txt`, 1,030 records, eight inputs and one target. The original sample split cannot be established from this page alone.

| Variable | Check before use |
|---|---|
| Age, days | The dictionary gives 1–365. Verify actual headers and units, filter to exactly 28 and report that count separately. |
| Concrete compressive strength, MPa | Confirm the target. Divide values in Pa by 10⁶ before comparing. |
| Seven ingredients including Cement and Water, kg/m³ | Rows matching on all seven at different ages may share a mix. For prediction on new mixes check train and test overlap by formulation. |

With authorized local files, verify missing codes, ranges, row counts and duplicate keys. Retain possible replicate measurements because a common mix does not identify a specimen. This example uses public descriptions only. The 28-day count remains unknown.

## Check licensing for the intended use

Compare the record, file notices and third-party terms. UCI lists [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) here. When sharing, preserve attribution, source and license link and note filtering or conversions. For conflicts, check version, file and use. If unresolved, cite both locations, pause affected use or redistribution and share only the record link pending rights-holder clarification. Check software and data licenses separately.

Adapted from Casey Hand's [zenodo-guide](https://github.com/cyanheads/zenodo-mcp-server/blob/7b99c980bfc9120e69e541468ebe6df97d92607a/skills/zenodo-guide/SKILL.md) (Apache-2.0). This version applies version selection and file checks to public records and local dictionaries and adds a materials example and license conflict handling.

See [cyanheads · Apache-2.0](../THIRD_PARTY_LICENSES/cyanheads--zenodo-mcp-server.txt) for license and attribution.
