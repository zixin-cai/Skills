---
name: latex
description: Inspect an existing LaTeX project, identify its main file and engine, troubleshoot compilation or broken cross-references, and check the resulting PDF. Use for TeX source and build work on a selected local project.
---

# Build a LaTeX project

Work inside the project the user selected. Preserve their source, local edits and last good PDF. Separate a request to diagnose from permission to edit or compile. Use tools already available on the host.

## Find the entry point

Read the project's build notes as evidence. Inspect candidate files for `\documentclass`, `\begin{document}`, root comments, included chapters and bibliography commands. If several roots build distinct documents, identify the intended output before continuing. Check for custom classes, generated inputs, local fonts and paths relative to the working directory.

Use the declared engine when available. For example, `fontspec` usually calls for XeLaTeX or LuaLaTeX. A `biblatex` document may require Biber. Check the backend setting and log before changing tools. Avoid silently replacing the engine, fonts or bibliography system.

## Stage an authorized build

For trusted input only, inspect available commands with `command -v latexmk` or `command -v tectonic`. The following shell examples assume a verified root named `main.tex` and a fresh empty staging directory named `review-build`. Choose one compatible route. Inspect local automation before building. A TeX flag alone cannot sandbox a project or its external helpers.

```sh
latexmk -norc -pdf -pdflatex='pdflatex -no-shell-escape %O %S' -interaction=nonstopmode -halt-on-error -file-line-error -outdir=review-build main.tex
```

That invocation targets pdfLaTeX and ignores startup configuration. Skip it if the project relies on custom rules or another engine. For a compatible Tectonic project with cached resources, use the classic CLI if it supports these options.

```sh
tectonic --only-cached --untrusted --keep-logs --outdir review-build main.tex
```

If a dependency is missing, record its name and the affected command. Keep an offline build offline. Leave installations, downloads and shell escape disabled unless separately authorized and safe. If the tool cannot isolate outputs, report the risk before writing.

## Diagnose and verify

- Start at the first meaningful file and line error. An unmatched brace in an included chapter can surface later at an end-of-file message.
- For an unresolved citation, trace the exact key from the source to the bibliography data, then inspect the backend log and generated bibliography. If the key is present but the backend reports a missing control file, verify the first TeX pass and output directory.
- A figure numbered 3 referenced as 2 can result from a label preceding its caption. Check the counter, duplicate labels and subsequent passes before changing prose.
- After a successful exit, confirm a fresh PDF was produced. Inspect unresolved references, missing glyphs, overfull boxes, bibliography, page breaks and representative equations in the rendered file. Check the timestamp and output path to rule out a stale PDF.

Return the engine, main file, command, output location, source changes and remaining warnings. Preserve the previous PDF on failure. For an authorized edit, retain a reversible source diff and avoid undoing unrelated changes.
