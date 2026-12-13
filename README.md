# Connected components of box graphs of automatic words

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25115847.svg)](https://doi.org/10.5281/zenodo.25115847)

Yitzchak Shmalo

Archived on Zenodo: https://doi.org/10.5281/zenodo.25115847

Current version on Zenodo: https://doi.org/10.5281/zenodo.25163655

## Abstract

Bell asked whether, for a k-automatic word w, the number of connected components of the variety P_N(A_w), the
reduced projection of the point space of the monomial algebra of w, is a k-regular function of N. This number equals
the number of components of a graph G_N on the factors of w of length N+1, in which two factors are joined when they
differ in one position and have a common infinite right extension. We prove that for every word of linear factor
complexity the number of factors of length N+1 minus the number of components of G_N, and the number of edges of G_N,
are eventually affine in N. This answers Bell's question positively for automatic words. The cycle
rank of G_N is eventually affine but need not be bounded: for a 4-automatic word it equals N-1. This
disproves two conjectures of Guideng.

## Files

- `connected-components-of-box-graphs-of-automatic-words.tex`, `.pdf`: the paper.
- `check_graphs.py`: builds G_N from long prefixes of the Thue-Morse, period-doubling, ternary, tribonacci and two
  sparse words and checks the values stated in the paper for N <= 21 (Python 3, standard library only). Run
  `python3 check_graphs.py`.
- `CHECK.log`: its output.

## Reference

The question is Question 8.1 of J. Bell, *Boxes in infinite words: complexity, automata, and point modules*,
arXiv:2611.21772, https://arxiv.org/abs/2611.21772.
