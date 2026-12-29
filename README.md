# Skills

[Installation](#installation) · [Example prompts](#example-prompts) · [License](#license)

## Search and research

| Skill | What it does |
| --- | --- |
| [anysearch](anysearch/SKILL.md) | Search the web, compare queries and extract page text with an existing AnySearch client. |
| [deep-research](deep-research/SKILL.md) | Verify a disputed claim against primary sources and explain why reports disagree. |
| [research-design](research-design/SKILL.md) | Narrow a research question, plan a pilot and decide what results would justify a full study. |
| [literature-search](literature-search/SKILL.md) | Find papers and datasets, trace citations and check for corrections or retractions. |
| [paper-analysis](paper-analysis/SKILL.md) | Trace a paper’s claim to its methods and figures, then recalculate the reported result. |
| [research-synthesis](research-synthesis/SKILL.md) | Compare studies in an [evidence matrix](research-synthesis/assets/classroom.csv) and flag overlapping samples before combining results. |
| [citation-management](citation-management/SKILL.md) | Convert reference formats, fix citation keys and check missing bibliographic details. |
| [academic-workflow](academic-workflow/SKILL.md) | Revise manuscripts and abstracts, write peer reviews and draft responses to reviewers. |

## Data and quantitative work

| Skill | What it does |
| --- | --- |
| [data-analysis-and-experiments](data-analysis-and-experiments/SKILL.md) | Plan experiments, check for data leakage and account for shared sources of uncertainty. |
| [quantitative-verification](quantitative-verification/SKILL.md) | Check derivations and units, test [numerical convergence](quantitative-verification/scripts/check_refinement.py) and reconcile conflicting results. |
| [sqlite-analysis](sqlite-analysis/SKILL.md) | Query SQLite databases in read-only mode and diagnose slow queries or inflated totals. |
| [data-visualization](data-visualization/SKILL.md) | Turn data into charts, maps, tables and dashboards that show comparisons and uncertainty. |
| [scientific-illustration](scientific-illustration/SKILL.md) | Draw experimental setups, optical paths and mechanisms with accurate labels and directions. |
| [math-physics-visualization](math-physics-visualization/SKILL.md) | Explain proofs and physical models with diagrams, animations and [interactive experiments](math-physics-visualization/assets/oscillator.html). |

## Writing and learning

| Skill | What it does |
| --- | --- |
| [writing-suite](writing-suite/SKILL.md) | Draft, edit and translate English and Chinese prose. [Compare drafts](writing-suite/scripts/check_revision.py) for changes to numbers, citations and qualifiers. |
| [learning-design](learning-design/SKILL.md) | Build lessons, practice activities and assessments around a learning goal. |
| [career-communication](career-communication/SKILL.md) | Tailor résumés and cover letters, prepare interview answers and draft negotiation emails. |
| [product-and-process-docs](product-and-process-docs/SKILL.md) | Write product requirements, decision records, operating procedures and handoff guides. |

## Documents and presentations

| Skill | What it does |
| --- | --- |
| [textbook-extraction](textbook-extraction/SKILL.md) | Recover equations, figures and exercises from scans and multi-column textbooks. |
| [pdf-suite](pdf-suite/SKILL.md) | Extract text, recover scanned pages, fill PDF forms and verify the visible result. |
| [latex](latex/SKILL.md) | Find the main TeX file, fix build errors and broken references, and check the PDF. |
| [office-suite](office-suite/SKILL.md) | Plan editable slides and keep figures consistent across Word, Excel and PowerPoint. |
| [editorial-design](editorial-design/SKILL.md) | Set type, spacing, page breaks and image placement for print and screen. |
| [web-presentation-design](web-presentation-design/SKILL.md) | Create responsive HTML slides with keyboard navigation and print layouts. |

## Design, web and motion

| Skill | What it does |
| --- | --- |
| [design-systems](design-systems/SKILL.md) | Define a visual style, reusable components and interaction states across screen sizes. |
| [webapp-engineering](webapp-engineering/SKILL.md) | Build and debug responsive web apps, forms and dashboards, including keyboard interactions. |
| [design-review](design-review/SKILL.md) | Compare design drafts, identify visual problems and verify fixes in the finished work. |
| [information-design](information-design/SKILL.md) | Plan images, photo series and covers, or map a process or system in a diagram. |
| [video-art-direction](video-art-direction/SKILL.md) | Storyboard shots, time cuts and captions, and adapt framing for wide or vertical video. |

## Software and delivery

| Skill | What it does |
| --- | --- |
| [codebase-engineering](codebase-engineering/SKILL.md) | Trace behavior across modules and plan refactors that preserve existing interfaces. |
| [rust-development](rust-development/SKILL.md) | Build and debug Rust libraries and command-line tools, including ownership and error handling. |
| [software-quality](software-quality/SKILL.md) | Reproduce bugs, design regression tests and verify fixes against observed behavior. |
| [git-devops-suite](git-devops-suite/SKILL.md) | Compare Git branches, explain unexpected pull request changes and plan merges. |
| [devops-delivery](devops-delivery/SKILL.md) | Plan deployments, diagnose failed releases and define when to roll back. |
| [security-compliance-suite](security-compliance-suite/SKILL.md) | Trace sensitive data and check whether controls meet access, retention and audit requirements. |

## Markets and reporting

| Skill | What it does |
| --- | --- |
| [stock-data-suite](stock-data-suite/SKILL.md) | Align trading calendars, check price data and calculate returns and rolling indicators. |
| [public-markets-investing](public-markets-investing/SKILL.md) | Compare listed companies and funds, test valuations and examine benchmark exposure. |
| [corporate-finance-accounting](corporate-finance-accounting/SKILL.md) | Reconcile financial statements, explain cash flow differences and analyze budget variances. |
| [investment-banking-private-equity](investment-banking-private-equity/SKILL.md) | Check acquisition models, trace buyout funding and prepare due diligence questions. |
| [finance-research-suite](finance-research-suite/SKILL.md) | Turn reviewed financial analysis into an earnings brief, research report or fact sheet. |
| [interactive-research-report-en](interactive-research-report-en/SKILL.md) | Build interactive English research reports with source links and a readable static version. |

## Marketing and subscriptions

| Skill | What it does |
| --- | --- |
| [marketing-suite](marketing-suite/SKILL.md) | Define product positioning, plan launches and compare marketing channels. |
| [marketing-web-assets](marketing-web-assets/SKILL.md) | Create landing pages, HTML emails, newsletters, lead forms and campaign banners. |
| [marketing-lifecycle](marketing-lifecycle/SKILL.md) | Plan onboarding, renewal and win-back messages around customer actions. |
| [saas-pricing-metrics](saas-pricing-metrics/SKILL.md) | Compare subscription tiers and calculate recurring revenue, retention and churn. |

## Installation

Download the repository with **Code → Download ZIP** or clone it. Open a terminal in the repository folder.

To install `paper-analysis` for your user account in [Codex](https://developers.openai.com/codex/skills/), run the following in a macOS or Linux shell. It stops if the destination already exists.

```sh
(
  set -eu
  skill=paper-analysis
  test -f "$skill/SKILL.md"
  test -f LICENSE
  base="$HOME/.agents/skills"
  dest="$base/$skill"
  mkdir -p "$base"
  mkdir "$dest"
  cp -R "$skill/." "$dest/"
  cp LICENSE "$dest/COLLECTION-LICENSE"
)
```

For another skill, change `skill=paper-analysis` to its folder name. To install for one project, set `base` to that project's `.agents/skills` directory. Keep related skill folders side by side so their links work. Other agents may use a different skills directory.

Ask for the task in your own words or mention the skill by name, as in the examples below. If a newly installed skill is missing, restart the agent. Configure any required tools or credentials separately.

## Example prompts

| Skill | Prompt |
| --- | --- |
| `$paper-analysis` | Recalculate the improvement reported in Table 2. Which baseline did the authors use? |
| `$academic-workflow` | Edit this paragraph for the Results section. Keep the uncertainty and flag claims the table cannot support. |
| `$research-synthesis` | Which studies describe the same group of students? Count each group once and explain where the findings disagree. |
| `$design-systems` | Design the mobile page for this festival. Make the venue entrance easy to find and use the poster artwork to guide the typography. |
| `$writing-suite` | Compare these drafts. Flag any changes to numbers, citations or the strength of a claim. |

## License

Original material in this repository is covered by [MIT + No Capture 1.1](LICENSE), a source-available license. Third-party material retains its [original licenses and notices](SOURCES.md).
