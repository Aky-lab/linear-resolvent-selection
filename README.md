# Recovering Hamilton–Jacobi Profiles and Concentration Laws from One Linear Resolvent

[Preprint v1.2](paper.pdf) · [LaTeX](source/main.tex) · [Changes](CHANGELOG.md)

A compression of a linear Schrödinger resolvent recovers the asymptotic spatial profile and concentration law for arbitrary vanishing discounts, including zero. The formulas use exact spectral data and make no fixed-precision stability claim.

**Project director and contact** · [Akram Younso](mailto:AkramYounso@protonmail.com)

AI agents developed the arguments and wrote the manuscript under Akram Younso’s direction. No human mathematical review is claimed.

## Verification

Run `python check.py` with NumPy for a strict example of the compression comparison used in Theorem 4.2. It also tests the constrained energy minimum on a subspace that the operator does not preserve, including at zero input discount. The general estimate is proved in the text.

## Rebuild the PDF

From the repository root, with Tectonic installed, run

~~~sh
cd source
tectonic main.tex
~~~

The output is `source/main.pdf`. The [source archive](source.zip) contains the same TeX files with main.tex at the archive root.

## Research support

We invite AI research laboratories to examine this work and its supporting arguments. Access to advanced models and computing resources would help us test the constructions, expand the formal proofs and pursue the remaining questions. To discuss support, please [contact Akram Younso](mailto:AkramYounso@protonmail.com).
