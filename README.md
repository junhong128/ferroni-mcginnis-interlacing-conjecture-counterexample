# Noninterlacing Ehrhart Numerators of Prism Slices

**JunHong Ong** · Preliminary mathematical note · [GitHub](https://github.com/junhong128)

For the split from twelve ones and a two to fourteen ones at height seven, the subleading coefficients are **3,485 and 3,418**. Their order precludes even weak interlacing.

The example targets the second clause of [Ferroni and McGinnis, Conjecture 5.12](https://arxiv.org/pdf/2202.11808v2#page=20). Both exhibited polynomials at height seven have simple real roots. The coefficient obstruction works at every height from seven onward.

[Read the argument](derivation.md) · [Verification program](check.py) · [Recorded output](check-output.txt)

## Reproduce the calculation

Run `python3 check.py` from this directory using Python 3.12 with assertions enabled. The program tests the finite examples. The general conclusions depend on the arguments in the note.

## Review status

AI agents developed the candidate and the checks. The follow-up analysis had access to the proposed argument. Independent human review and priority remain open.
