# DSCI602 — Final Report (technical review r4)

**Fairness-Aware Bandits for Network Routing in Quantum Settings**

*via Multi-Armed, Contextual, and Informative Contextual Decision Spectra*

December 12, 2026. Technically accepted r4 working edition, prepared for the author's independent final revision. This is not a submission confirmation.

## Current manuscript

- [Report PDF — r4](DSCI602-Final-Report-r4.pdf): eight body pages plus references.
- [Separate supplement PDF — r4](DSCI602-Final-Supplement-r4.pdf): ten pages.
- [Editable report](main.tex), [supplement](supplement.tex), [shared preamble](preamble.tex), and [bibliography](references.bib).

## Supplement syntax highlighting

The editable supplement adds a presentation-only syntax palette for its two algorithm blocks: teal for inputs/outputs and policy types, purple for control flow, blue for operations, and amber for constraints and thresholds. Algorithm wording, equations, numerical results, and instructor revision markings are unchanged.

The checked-in report and supplement PDFs remain the exact accepted r4 artifacts. Recompile the updated source to render the new algorithm colors; do not treat the archived PDFs as a rendering of that styling update.

## Preserved rough-draft versions

- [Exact graded rough-draft manuscript PDF](archive/rough-draft/DSCI602-Report-Rough-Draft-Graded.pdf). The original submitted manuscript bytes are preserved (484,853 bytes, SHA-256 `59ac0cd66caaa0e4f64668792f6149e22cdfe8b772d54c3234f4004a23b06bf1`).
- [Previous instructor-repository review PDF](archive/rough-draft/DSCI602-Report-Rough-Draft-pre-r4.pdf). This is the later repository revision, not the exact graded artifact.
- [Complete previous instructor source and history](https://github.com/pzg8794/DSCI602-Report_Rough_Draft/tree/backup/instructor-pre-r4-2026-12-12) (commit `cc6fab8f0a9feca8a563efd97b1e1edd7f4dbd99`). The exact historical TeX build of the graded manuscript remains unestablished.

## Compile

In Overleaf, use `main.tex` as the main document and pdfLaTeX as the compiler. The report uses the shared preamble, figures, aggregate result tables and BibTeX bibliography.

For a local TeX Live or MacTeX installation with latexmk and Poppler, the supplied build helper runs the ordered report/supplement compilation passes:

```sh
python3 build_review.py --output /absolute/path/to/a-new-build-directory
```

The output directory must not already exist. The supplement depends on the main document's generated auxiliary and bibliography files; the helper builds both in the correct order.

## Reproducibility and scope

The manuscript, vector figures and aggregate tables are the accepted r4 source files. Building them does not run scientific experiments. Underlying experiment histories, restricted inputs and private review records are maintained separately. Contact the author for authorized access.

The independent author revision remains pending. Existing instructor revision markings are preserved.

Contact: Piter Z. Garcia — pzg8794@g.rit.edu.
