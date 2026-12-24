# The sharp Froude number for irrotational solitary gravity waves

Xiuzhi Yang

[Read the manuscript](paper.pdf) · [LaTeX source](paper.tex) · [Proof guide](proof/guide.md) · [Interval table](proof/bounds.csv)

Theorem 1.1 gives the sharp upper speed and its equality case. Section 1 defines the class of waves. Section 9 closes the comparison. Theorem 10.1 describes the supercritical family. Appendix A lists all intervals used in the global comparison.

## Reproduce the numerical proof

Use Python 3.12 and the pinned package in `requirements.txt`. The calculation was tested with Python 3.12.14, python-flint 0.9.0 and FLINT 3.6.0 on Linux. The checks run offline once the dependency has been installed. The following commands use a POSIX shell from the directory containing this file.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
make verify JOBS=4
```

The default is one process. The worker count affects scheduling only. The main check evaluates the scalar inequalities, verifies all 35 parameter intervals, checks their intersections and compares the resulting table with both `proof/bounds.csv` and `cover.tex`. A failed inequality terminates the program with an error. A complete successful run prints `All 35 intervals agree with the CSV and Appendix A.`

The equivalent commands without Make are

```sh
mkdir -p build
python proof/constants.py
python proof/verify.py --jobs 4 > build/bounds.csv
python proof/table.py build/bounds.csv
```

For a second run with 256-bit arithmetic, 13 additional nodes on each row and reversed pole order, use

```sh
make cross-check JOBS=4
```

This changes the order of polynomial multiplications and the interpolation grid. The table check accounts for the extra nodes and requires every other column to agree. Both runs rely on the inclusion guarantees of Arb. To inspect a single row, use `python proof/verify.py --row center` or replace `center` by a row name such as `B01`. A single row checks only that interval.

## Build the article

Use pdfLaTeX with a TeX Live installation including the AMS packages, Palatino, Helvetica, Latin Modern, microtype, TikZ, titlesec, fancyhdr, booktabs, caption, hyperref and bookmark.

```sh
make pdf
```

The three passes produce `build/paper.pdf` with cross-references and bookmarks. All figure coordinates and bibliography entries are in the LaTeX sources. To reproduce the illustrative coordinates of Figure 1, run `python proof/figure.py > build/profile.tex` after creating the build directory. Neither figure enters the verification.

## File integrity

Run `make integrity` or `sha256sum --check SHA256SUMS` to compare the distributed files with their digests. All generated files are written to `build/` by the Make targets.
