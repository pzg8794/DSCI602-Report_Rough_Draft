# DSCI602 — Report Rough Draft

**Fairness-Aware Bandits for Network Routing in Quantum Settings**

*via Multi-Armed, Contextual, and Informative Contextual Decision Spectra*

Rough report draft shared for instructor feedback, December 3, 2026.

## Read the report

**[Open the report PDF](DSCI602-Report-Rough-Draft.pdf)**

The single PDF contains the eight-page report, references on page 9, and Appendices A–E on pages 10–11, including the architecture and domain workflow.

The editable manuscript is [main.tex](main.tex), with [references.bib](references.bib) and [appendices.tex](appendices.tex).

## Contents

- `main.tex`: main manuscript and its scientific discussion.
- `references.bib`: bibliography.
- `appendices.tex`: the five appendices included by `main.tex`.
- `figures/`: the vector figures and TikZ diagram source used in the report.
- `results/`: the four aggregate table inputs and the 20-cell Oracle-gap summary used in the report.
- `DSCI602-Report-Rough-Draft.pdf`: compiled review copy.

## Compile

Use **pdfLaTeX** with BibTeX. In Overleaf, set the main document to `main.tex` and the compiler to pdfLaTeX.

For a local TeX Live or MacTeX installation with `latexmk`:

```sh
latexmk -norc -pdf -interaction=nonstopmode -halt-on-error -outdir=build main.tex
```

The combined local output is `build/main.pdf`. The source uses standard IEEEtran, TikZ/PGFPlots, tcolorbox, and algorithm packages.

## Reproducibility

The included manuscript source, vector figures, diagrams, and aggregate tables are sufficient to reproduce the report PDF. Building the paper does not run experiments.

Underlying experiment states, prepared datasets, and native replay histories are maintained separately with controlled access. Contact the author about access needed to reproduce the scientific analyses. The paper retains the relevant citations, experimental counts, preliminary-result qualifications, and limitations.

Contact: Piter Z. Garcia — pzg8794@g.rit.edu.

The Oracle-gap summary in results/oracle-gap-by-threat.csv uses the registered Hybrid sweep, six cohorts and ten horizons per allocator–threat cell. Efficiency is the mean of each policy reward divided by its own experiment-specific Oracle reward, multiplied by 100. Gap closure is epoch-greedy efficiency minus informed-pursuit efficiency, in percentage points. The early route-Jain comparisons retain their separate three-horizon scope.
