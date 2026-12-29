# Everyday text, notices and handouts

Determine whether readers need an answer, instructions, a numerical comparison or several pages of continuous reading. Honor templates, local conventions and fixed wording. Preserve wording and order for layout-only work. The fictional examples demonstrate Chinese typography and mixed Chinese–Latin copy. Treat sizing and spacing as trials when no template exists.

## One notice across media

- **Chat.** For “下午还上课吗？” answer “照常上课，地点改到 **B203**。请带上第 3 次作业。” Emphasize only the change. Keep it clear without bold or a heading.
- **Email.** Use “下午课程改至 B203，时间不变” so a truncated mobile subject still conveys the change. Give class, date and time first, then what to bring in a separate paragraph. Place exceptions directly after the relevant action. Separate plain-text paragraphs with blank lines and avoid space-built columns.
- **Posted notice.** If multiple courses share a venue, identify course and class first, then “下午改至 B203”, date and time, with materials lower down. For one class at the old classroom, lead with the new room. Step back to the expected distance and identify both course and destination.
- **Long Markdown document.** Put the notice under the affected session heading. Use real heading levels for navigation, ordered lists for sequences and bullets for supplies. Soft-wrap ordinary prose. Preserve verse, addresses, quotations, explicit breaks and code indentation. Try a sentence for one two-item comparison before adding a wide table that requires phone scrolling.

## Set density with real copy

Test a sentence containing Han characters, digits, Latin abbreviations and parentheses. Compare apparent size, baseline, bold fallback and interline gaps. Keep more space above a heading than below. Separate paragraphs with spacing or first-line indentation. Use hanging indents to align wrapped clauses under the first character.

| Context | First trial | Adjustment |
|---|---|---|
| Long Chinese web article | Body 1rem, line height 1.7, maximum measure 36em, paragraph space after 0.7em. Subhead 1.25rem semibold | If readers lose their place, narrow the column or try 1.8. Try 1.6 if adjacent lines look like separate paragraphs on narrow screens. Respect font preferences and zoom. |
| A4 worksheet | Body 12 pt at 1.5 spacing. Subhead 15 pt with 12 pt before and 6 pt after | For overflow, check empty paragraphs, wide question-number columns and extra spacing. Release fixed leading around fractions and scripts. Allow enough lines for actual handwritten solutions. |

At 36em, expect roughly 36 full-width characters depending on font and punctuation. Impeccable's 45–75ch is a Latin-text starting point. The `ch` unit measures the advance of the digit 0, so it cannot count Han characters directly. See [print measures](print-art-direction.md).

## Check mixed-script boundaries individually

1. **Protect literals.** Following Fenng's technical Markdown example, change `使用API获取数据` to `使用 API 获取数据`. Space by visible link text, as in `参见 [API](./api.md) 说明` and `参见[安装说明](./setup.md)`. Adjust only outside markup. Preserve destinations, filenames, versions, commands, formula source and verbatim quotations. Check rendered automatic interscript spacing before adding spaces.
2. **Follow sentence punctuation.** Write “应用程序接口（API）” in Chinese prose and keep `sum(x, y)` intact. Keep the English period in “Save as PDF.” Usually omit spaces around full-width Chinese punctuation. Retain regional and manuscript quotation styles. Avoid opening brackets and quotes at line ends and commas, stops and closing brackets at line starts. Keep “……” and “——” intact where possible. See the [W3C Chinese Layout Requirements draft](https://www.w3.org/TR/clreq/).
3. **Keep quantities together.** Write `200 ms`, `25 °C` and plane angle `90°`. Ordinary product copy can use `50%`. Use `50 %` when SI conventions apply, per [NIST SI Guide, chapter 7](https://www.nist.gov/pml/special-publication-811/nist-guide-si-chapter-7-rules-and-style-conventions-expressing-values). In fixed layouts, try nonbreaking spaces between short values and units. Preserve copyable command characters. For “−5 °C 至 −2 °C”, verify minus signs, endpoints, source precision and inclusivity.
4. **Break headings by meaning.** If the fixed heading “第 3 次作业提交说明（含补交安排）” leaves “排）” alone, move “（含补交安排）” together. Match language metadata such as `lang="zh-CN"` to content. Try `line-break: strict` and `word-break: normal` for Chinese prose, `text-wrap: balance` for short headings and `text-wrap: pretty` for paragraphs. Retain normal wrapping as fallback. Scope `overflow-wrap: anywhere` to overflow risks such as long URLs. Check narrow, wide and zoomed layouts without hard-coding one width's breaks. Adjust measure for lone final characters. Use pagination controls for isolated lines across pages.

## Numerical lookup and calculations

For deviation comparisons, put comparable values in one column and units in its header. Left-align IDs and preserve leading zeros. Right-align values with `font-variant-numeric: tabular-nums` where supported. For mixed precision use decimal tabs or equivalent alignment and retain original digits.

| 样本 | 偏差（mm） | 备注 |
| :--- | ---: | :--- |
| 007 | −0.20 | 初测 |
| 008 | 0.00 | 初测 |
| 009 | — | 未测 |

The dash means unmeasured, distinct from zero. Without Markdown table support, use one line per sample and restore units. Repeat headers across pages. Move long notes below wide tables and index by sample ID.

Keep question numbers with the first line, indent subquestions and place givens near calculations. Set long derivations on separate lines, aligning equality signs. In an amsmath-compatible environment, preserve the square in line one and cross terms in line two.

```latex
\begin{aligned}
(x+y+z)^2 &= (x+y)^2 + 2z(x+y) + z^2 \\
          &= x^2 + y^2 + z^2 + 2xy + 2xz + 2yz
\end{aligned}
```

For narrower measures, wrap the second line before a plus sign and indent within the right-hand side. Keep signs, fractions and scripts intact. Check terms, parentheses and numbering. Leave answer space where needed and include worked solutions only in the designated edition.

- **Editable Word.** Use paragraph styles, automatic numbering, native tables and editable math. Apply Keep with next (“与下段同页”) to headings. Keep short stems with the first question and break long questions between parts. Avoid chaining an entire section. Add a line to a stem in a copy and check subsequent reflow, numbering and answer areas.
- **Fixed PDF.** Inspect actual exports page by page for headers, numbering, continuations, equation bounds and answer areas. Read small type at actual size. Test copying mixed Chinese–Latin text and a negative number. Also inspect for missing glyphs, fallback and clipping.

## Adaptations and credits

- [Impeccable · typeset](https://github.com/pbakaus/impeccable/blob/6e7765487e0753ba4ac7fd9cd8af6b6086e7d78a/plugin/skills/impeccable/reference/typeset.md) (Apache-2.0) informed reading tasks, type roles, Latin measure, paragraph rhythm and zoom tests.
- [Fenng · 中文技术文档](https://github.com/Fenng/Tech-Doc-Style-Chinese/blob/cde3a4725256374dea20f4bc1196bfae5c543893/SKILL.md) and [术语与排版](https://github.com/Fenng/Tech-Doc-Style-Chinese/blob/cde3a4725256374dea20f4bc1196bfae5c543893/references/terminology-and-typography.md) (MIT) informed literal protection, link boundaries, API spacing and unit examples.
- [Apply Chinese Typesetting](https://github.com/jackbo9/clreq-web-typesetting-skill/blob/2a9debe1ea57e309ca91dd69a0d3bc6034338053/skills/apply-chinese-typesetting/SKILL.md) (MIT) informed language metadata, line-breaking prohibitions, mixed-script spacing, Chinese leading and narrow-screen fallback. The sizes, notices and exercises above are local adaptations.

See [Fenng · MIT](../THIRD_PARTY_LICENSES/Fenng--Tech-Doc-Style-Chinese.txt), [jackbo9 · MIT](../THIRD_PARTY_LICENSES/jackbo9--clreq-web-typesetting-skill.txt), [pbakaus · NOTICE](../THIRD_PARTY_LICENSES/impeccable-NOTICE.txt), [pbakaus · Apache-2.0](../THIRD_PARTY_LICENSES/pbakaus--impeccable.txt).
