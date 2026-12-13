"""Build the combined LaTeX report and appendices in a new directory."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="New output directory")
    output = parser.parse_args().output.resolve()
    if output.exists():
        parser.error("Choose a new output directory.")

    source = Path(__file__).resolve().parent
    date = "1797116400"
    environment = dict(os.environ, SOURCE_DATE_EPOCH=date, FORCE_SOURCE_DATE="1", TZ="UTC")
    with tempfile.TemporaryDirectory(prefix="dsci602-report-build-") as temporary:
        build = Path(temporary)
        for name in ("main.tex", "preamble.tex", "appendices.tex", "references.bib"):
            shutil.copy2(source / name, build / name)
        for name in ("figures", "results"):
            shutil.copytree(source / name, build / name)
        result = subprocess.run(
            ["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
            cwd=build, env=environment, text=True, stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
        )
        if result.returncode:
            raise SystemExit(result.stdout)

        pdf = build / "main.pdf"
        log = build / "main.log"
        text = subprocess.check_output(["pdftotext", "-raw", str(pdf), "-"], text=True)
        pages = [page for page in text.split("\f") if page.strip()]
        references = next(
            (i for i, page in enumerate(pages, 1) if re.match(r"\s*REFERENCES\s*\[1\]", page)),
            None,
        )
        appendix = next(
            (i for i, page in enumerate(pages, 1) if re.match(r"\s*APPENDIX A\b", page)),
            None,
        )
        warnings = [
            line for line in log.read_text().splitlines()
            if any(term in line for term in ("LaTeX Warning", "Package hyperref Warning", "Overfull"))
        ]
        receipt = {
            "pages": len(pages),
            "references_start": references,
            "appendix_start": appendix,
            "sha256": hashlib.sha256(pdf.read_bytes()).hexdigest(),
            "warnings": warnings,
        }
        output.mkdir(parents=True)
        for name in ("main.pdf", "main.log", "main.bbl", "main.blg", "main.aux"):
            shutil.copy2(build / name, output / name)
        (output / "BUILD-RECEIPT.json").write_text(json.dumps(receipt, indent=2) + "\n")
        print(json.dumps(receipt, indent=2))
        if not references or references > 9 or not appendix or appendix <= references or warnings:
            raise SystemExit("Review the page boundaries or build warnings in the output directory.")


if __name__ == "__main__":
    main()
