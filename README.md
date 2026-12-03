# DSCI602 — Report Rough Draft

**Fairness-Aware Bandits for Network Routing in Quantum Settings**

*via Multi-Armed, Contextual, and Informative Contextual Decision Spectra*

Rough report draft shared for instructor feedback, December 3, 2026.

## Read the report

**[Open the report PDF](DSCI602-Report-Rough-Draft.pdf)** · [Separate appendix PDF](DSCI602-Report-Rough-Draft-Appendix.pdf)

The report contains eight body pages plus one reference page. The two-page appendix contains Appendices A–E, including the architecture and domain workflow.

The editable manuscript is [main.tex](main.tex), with [references.bib](references.bib) and [appendices.tex](appendices.tex).

## Contents

- `main.tex`: main manuscript and its scientific discussion.
- `references.bib`: bibliography.
- `supplement.tex` and `appendices.tex`: standalone appendix and its supporting explanations and diagrams.
- `figures/`: the vector figures and TikZ diagram source used in the report.
- `results/`: the four aggregate table inputs used in the report.
- `DSCI602-Report-Rough-Draft.pdf`: compiled review copy.

## Compile

Use **pdfLaTeX** with BibTeX. In Overleaf, set the main document to `main.tex` and the compiler to pdfLaTeX.

For a local TeX Live or MacTeX installation with `latexmk`:

```sh
latexmk -norc -pdf -interaction=nonstopmode -halt-on-error -outdir=build main.tex
latexmk -norc -pdf -interaction=nonstopmode -halt-on-error -outdir=build supplement.tex
```

The local outputs are `build/main.pdf` and `build/supplement.pdf`. The source uses standard IEEEtran, TikZ/PGFPlots, tcolorbox, and algorithm packages.

## Reproducibility

The included manuscript source, vector figures, diagrams, and aggregate tables are sufficient to reproduce the report PDF. Building the paper does not run experiments.

Underlying experiment states, prepared datasets, and native replay histories are maintained separately with controlled access. Contact the author about access needed to reproduce the scientific analyses. The paper retains the relevant citations, experimental counts, preliminary-result qualifications, and limitations.

Contact: Piter Z. Garcia — pzg8794@g.rit.edu.
