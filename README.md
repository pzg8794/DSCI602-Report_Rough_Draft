# DSCI602 — Final Report with Appendices

**Fairness-Aware Bandits for Network Routing in Quantum Settings**

*via Multi-Armed, Contextual, and Informative Contextual Decision Spectra*

December 18, 2026. Combined working edition for advisor review, based on the preserved r4 manuscript.

## Current manuscript

- [Combined report PDF](DSCI602-Final-Report-With-Appendices.pdf) contains the report on pages 1–8, references on page 9, and appendices on pages 10–20. The [corrected-selector evidence register](results/BACKFILL-2026-12-14.md) supports Appendix J, Table XXVI on page 19. Appendix L on page 20 reports **BalanceAwareDual (Dual)** as a proof of concept on 46 matched Hybrid P159 conditions without attack (Table XXVII). Dual met both constituent targets in 16 of 21 T and 13 of 25 Tb settings. Three retry controls and three repaired Adaptive cases appear separately. The standardized UCB and QBGP grids (Table XXVIII) compare individual policies. Earlier M4 trials remain separate.
- [Main source](main.tex) builds the entire PDF and includes [the appendix source](appendices.tex) after the shared bibliography.
- Archived copies retain the [report-only PDF](archive/DSCI602-Final-Report-r4.pdf) and [separate supplement](archive/DSCI602-Final-Supplement-r4.pdf) from the split r4 build.
- The final-report rubric expressly exempts references from the eight-page limit. It leaves the treatment of the appendix unspecified.

## Preserved rough-draft versions

- [Exact graded rough-draft manuscript PDF](archive/rough-draft/DSCI602-Report-Rough-Draft-Graded.pdf). The original submitted manuscript bytes are preserved (484,853 bytes, SHA-256 `59ac0cd66caaa0e4f64668792f6149e22cdfe8b772d54c3234f4004a23b06bf1`).
- [Previous instructor-repository review PDF](archive/rough-draft/DSCI602-Report-Rough-Draft-pre-r4.pdf). This is the later repository revision, not the exact graded artifact.
- [Complete previous instructor source and history](https://github.com/pzg8794/DSCI602-Report_Rough_Draft/tree/backup/instructor-pre-r4-2026-12-12) (commit `cc6fab8f0a9feca8a563efd97b1e1edd7f4dbd99`). The exact historical TeX build of the graded manuscript remains unestablished.

## Compile

In Overleaf, use `main.tex` as the main document and pdfLaTeX as the compiler. The report uses the shared preamble, figures, aggregate result tables and BibTeX bibliography.

For a local TeX Live or MacTeX installation with latexmk and Poppler, the supplied build helper compiles the single main document:

```sh
python3 build_review.py --output /absolute/path/to/a-new-build-directory
```

Choose a new output directory. The helper runs the LaTeX and BibTeX passes needed to resolve references within the combined document.

## Reproducibility and scope

The frozen step implementation and saved records identify the same learner as `EligibleAllocationAwareDual` in `quantum_project` at `9e7a09b7c1aa59cbe7639c49176d2dab55cf27ff`, `Dynamic_Routing_Eval_Framework/daqr/algorithms/pursuit_epoch_eligibility.py` (line 34). Both names refer to one experimental arm.

The working edition distinguishes historical r4 evidence from later comparisons. The HIGH M0 table also displays the recorded totals per destination. The PDF links to the current instructor repository. Building the report runs no experiments. Underlying experiment histories, restricted inputs and private review records are maintained separately. Contact the author for authorized access.

Table XV precedes the discussion on page 8. [Algorithm 3](results/dual-rule.tex) in Appendix H on page 17 gives the selection and credit rules. Appendix L on page 20 reports the pilot. Existing instructor revision markings are preserved.

Contact: Piter Z. Garcia — pzg8794@g.rit.edu.
