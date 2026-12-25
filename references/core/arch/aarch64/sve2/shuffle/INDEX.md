# SVE2: table lookups and unpacking halves

- Open when SVE2 code extends the first or second half of an integer vector to lanes twice as wide. [SVE2: unpacking the low and high half with `svunpklo` and `svunpkhi`](svunpklo-svunpkhi.md).
- Open when SVE2 code turns a predicate for narrow lanes into two predicates for lanes twice as wide. [SVE2: unpacking half of a predicate with `svunpklo_b` and `svunpkhi_b`](svunpklo-b-svunpkhi-b.md).
- Open when SVE2 code permutes lanes by indices that reach across a pair of vectors. [SVE2: table lookup in two vectors with `svtbl2`](svtbl2.md).
- Open when SVE2 code permutes lanes and passes a fallback vector for the lanes the lookup does not fill. [SVE2: merging table lookup with `svtbx`](svtbx.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
