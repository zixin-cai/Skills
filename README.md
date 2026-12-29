# Skills

A collection of agent skills for work that benefits from a second look. Check whether two papers count the same people, edit a sentence without changing the evidence, or see whether a slide can be read from the back of a room.

**Start with the task.** Each folder has one `SKILL.md`. Follow the linked examples or checks only when they help. The instructions are in English, with Chinese writing guidance and bilingual examples where language matters. Deliver in the language the reader needs.

## Try one

| What you want to do | A prompt to try |
| --- | --- |
| Revise a paper | “Edit this paragraph for Results. Keep the uncertainty, and flag claims that the table cannot support.” |
| Check research | “Which reports describe the same group of students? Count each group once and show the conflicting results.” |
| Design a page | “Make the entrance easy to find on a phone. Give the page a visual detail that could only belong to this event.” |
| Check the revision | “Compare these drafts for changed numbers, citations and qualifications. Tell me where I need to read the source again.” |

## Install locally

Read the relevant folder before enabling it. For [Codex](https://developers.openai.com/codex/skills/), a project can keep skills in `.agents/skills/`. Download this repository with **Code → Download ZIP** or clone it, then open a terminal in the extracted folder. This example copies just one skill into the current user's skill directory. It stops before replacing an existing skill.

```sh
(
  set -eu
  test -f paper-analysis/SKILL.md
  dest="$HOME/.agents/skills/paper-analysis"
  mkdir -p "$HOME/.agents/skills"
  mkdir "$dest"
  cp -R paper-analysis/. "$dest/"
)
```

For a project-only install, use the project's `.agents/skills` directory as the parent instead. Review what you copy. Nothing in these steps runs an installer or configures a service.

To keep cross-skill links intact, put the related folders beside one another, preserving their names. In another host, use its documented discovery directory. Reopen your agent if its catalog is stale. Ask naturally, or name a skill explicitly in a compatible client, for example `$paper-analysis`. Check that the agent actually read the relevant guide before trusting a specialized result.

Most entries are usable as written. Selected folders include optional local checks and offline examples. Read the individual dependency notes first. Search, live data, rendering and other services require your own tools and permission. [AnySearch](anysearch/SKILL.md) is an optional client usage guide. Supply any credentials through your own environment, outside this repository. Never send confidential material to external tools without permission.

## Choose by outcome

- For a review, [find papers](literature-search/SKILL.md), [check one result](paper-analysis/SKILL.md), then [combine comparable evidence](research-synthesis/SKILL.md). Stop at the requested stage.
- For graphics, [plot measurements](data-visualization/SKILL.md), [draw mechanisms](scientific-illustration/SKILL.md) or [direct an image](information-design/SKILL.md). Each has a different standard of correctness.
- For a deck, choose [editable office slides](office-suite/SKILL.md) or [browser slides](web-presentation-design/SKILL.md). For a reading copy, start with [editorial layout](editorial-design/SKILL.md).
- For web work, [establish the design](design-systems/SKILL.md), [implement it](webapp-engineering/SKILL.md) or [review existing work](design-review/SKILL.md). A visual example is a comparison point, never a mandatory house style.

## 45 skills in 8 groups

[Search and research](#search-and-research) · [Data and quantitative work](#data-and-quantitative-work) · [Writing and learning](#writing-and-learning) · [Documents and presentations](#documents-and-presentations) · [Design, web and motion](#design-web-and-motion) · [Software and delivery](#software-and-delivery) · [Markets and reporting](#markets-and-reporting) · [Marketing and subscriptions](#marketing-and-subscriptions)

### Search and research

| Skill | When to use it |
| --- | --- |
| [anysearch](anysearch/SKILL.md) | Run a second public web search, compare several queries or extract one page. |
| [deep-research](deep-research/SKILL.md) | Resolve a disputed claim using primary sources and counterevidence. |
| [research-design](research-design/SKILL.md) | Choose a tractable question and define what would change the decision. |
| [literature-search](literature-search/SKILL.md) | Find papers, follow citations and locate the exact dataset release. |
| [paper-analysis](paper-analysis/SKILL.md) | Check one paper against its methods, figures and reported metrics. |
| [research-synthesis](research-synthesis/SKILL.md) | Combine studies without counting the same participants twice. |
| [citation-management](citation-management/SKILL.md) | Fix a bibliography, reconcile metadata or change citation styles. |
| [academic-workflow](academic-workflow/SKILL.md) | Edit a manuscript, calibrate claims and answer reviewers. |

### Data and quantitative work

| Skill | When to use it |
| --- | --- |
| [data-analysis-and-experiments](data-analysis-and-experiments/SKILL.md) | Design a validation split, check leakage and separate shared measurement errors. |
| [quantitative-verification](quantitative-verification/SKILL.md) | Test derivations, units, numerical convergence and calculation discrepancies. |
| [sqlite-analysis](sqlite-analysis/SKILL.md) | Inspect a database and validate a join or aggregate without changing data. |
| [data-visualization](data-visualization/SKILL.md) | Choose encodings for measured data, intervals, dense tables and maps. |
| [scientific-illustration](scientific-illustration/SKILL.md) | Draw an experiment, mechanism or optical path with defensible annotations. |
| [math-physics-visualization](math-physics-visualization/SKILL.md) | Connect a mathematical model to a diagram or interactive demonstration. |

### Writing and learning

| Skill | When to use it |
| --- | --- |
| [writing-suite](writing-suite/SKILL.md) | Edit English or Chinese prose, preserve voice, translate and check revisions. |
| [learning-design](learning-design/SKILL.md) | Teach a concept at different levels and test for misconceptions. |
| [career-communication](career-communication/SKILL.md) | Adapt a CV to a role and prepare evidence-based interview answers. |
| [product-and-process-docs](product-and-process-docs/SKILL.md) | Translate decisions into requirements, acceptance tests and operating procedures. |

### Documents and presentations

| Skill | When to use it |
| --- | --- |
| [textbook-extraction](textbook-extraction/SKILL.md) | Recover equations, tables and exercises from difficult scans and column layouts. |
| [pdf-suite](pdf-suite/SKILL.md) | Check PDF form values, page geometry and visible output. |
| [latex](latex/SKILL.md) | Diagnose missing references, package errors and reproducible TeX builds. |
| [office-suite](office-suite/SKILL.md) | Plan editable slides, coordinate documents and audit spreadsheet handoffs. |
| [editorial-design](editorial-design/SKILL.md) | Set type, page rhythm, figure placement and print or screen layouts. |
| [web-presentation-design](web-presentation-design/SKILL.md) | Build a presentation for a browser with keyboard navigation and readable slides. |

### Design, web and motion

| Skill | When to use it |
| --- | --- |
| [design-systems](design-systems/SKILL.md) | Choose a visual direction and map content and states to components and tokens. |
| [webapp-engineering](webapp-engineering/SKILL.md) | Implement a responsive website or app with predictable interactions. |
| [design-review](design-review/SKILL.md) | Compare existing drafts and verify a specific visual correction. |
| [information-design](information-design/SKILL.md) | Direct a photo series, cover or illustration, or diagram a process. |
| [video-art-direction](video-art-direction/SKILL.md) | Plan shots, cuts, captions and reframing around what viewers need to see. |

### Software and delivery

| Skill | When to use it |
| --- | --- |
| [codebase-engineering](codebase-engineering/SKILL.md) | Refactor module boundaries, callers or tools while preserving contracts. |
| [rust-development](rust-development/SKILL.md) | Diagnose ownership, async and Cargo workspace issues. |
| [software-quality](software-quality/SKILL.md) | Reproduce a regression and verify the fix from observable behavior. |
| [git-devops-suite](git-devops-suite/SKILL.md) | Investigate changes, review a pull request or diagnose a failed CI run. |
| [devops-delivery](devops-delivery/SKILL.md) | Plan a rollout, validate health signals and prepare a rollback. |
| [security-compliance-suite](security-compliance-suite/SKILL.md) | Assess a defensive control and identify missing evidence or secret exposure. |

### Markets and reporting

| Skill | When to use it |
| --- | --- |
| [stock-data-suite](stock-data-suite/SKILL.md) | Check market data, dates and price conventions before analysis. |
| [public-markets-investing](public-markets-investing/SKILL.md) | Compare listed businesses, test market assumptions and build scenarios. |
| [corporate-finance-accounting](corporate-finance-accounting/SKILL.md) | Reconcile balances and trace differences to supporting records. |
| [investment-banking-private-equity](investment-banking-private-equity/SKILL.md) | Challenge a deal model and prepare a diligence or investment decision. |
| [finance-research-suite](finance-research-suite/SKILL.md) | Publish an approved financial analysis without changing its conclusions. |
| [interactive-research-report-en](interactive-research-report-en/SKILL.md) | Make an existing research report explorable in a browser. |

### Marketing and subscriptions

| Skill | When to use it |
| --- | --- |
| [marketing-suite](marketing-suite/SKILL.md) | Write a campaign, refine product copy or investigate search visibility. |
| [marketing-web-assets](marketing-web-assets/SKILL.md) | Create a compatible HTML email or campaign landing page. |
| [marketing-lifecycle](marketing-lifecycle/SKILL.md) | Model cancellations, failed renewals and customer recovery paths. |
| [saas-pricing-metrics](saas-pricing-metrics/SKILL.md) | Evaluate tier changes, recurring revenue and retention. |

## Examples and checks

- Open the [interactive oscillator](math-physics-visualization/assets/oscillator.html) in a browser after downloading the file. Change damping and compare velocity with the slope of displacement.
- Use the [worked evidence matrix](research-synthesis/assets/classroom.csv) to practice spotting repeated samples. Its data are fictional.
- Run `python3 quantitative-verification/scripts/check_refinement.py --help` or `python3 writing-suite/scripts/check_revision.py --help` from a checkout for the local checkers. A passing comparison cannot establish that a claim is true.

## Sources and scope

The collection includes original examples and adaptations. [Source notes and licenses](SOURCES.md) link methods to their upstream versions, authors and notices. Keep the applicable notices with copies. Third-party terms cover their respective material. No separate open-source license is granted here for the remaining original material.

This is a portable edition. Some entries explain the workflow using tools you already have. Check calculations, permissions, outputs and source material for your use case. Examples are illustrative and do not authorize publication, account changes or transactions.
