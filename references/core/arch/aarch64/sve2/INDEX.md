# SVE2 intrinsics

- Open when SVE2 code builds a predicate for a descending loop or for two pointers that may overlap, with `svwhilege`, `svwhilegt`, `svwhilerw` or `svwhilewr`. [SVE2: loop predicates that count down or avoid aliasing](predicates/INDEX.md).
- Open when SVE2 code loads each lane from its own address with a hint that the data will not be reused soon, with `svldnt1_gather` or an extending form. [SVE2: non-temporal gather loads](gather-load/INDEX.md).
- Open when SVE2 code stores each lane to its own address with a hint to bypass the cache, with `svstnt1_scatter` or a truncating form. [SVE2: non-temporal scatter stores](scatter-store/INDEX.md).
- Open when SVE2 code adds neighboring lanes, accumulates absolute differences, chains carries for big integers or adds complex numbers. [SVE2: accumulating, pairwise, carrying and complex addition](add-and-subtract/INDEX.md).
- Open when SVE2 code adds or subtracts narrow lanes into lanes twice as wide, taking the bottom or top elements, as with `svaddlb` and `svsubwt`. [SVE2: widening addition and subtraction](widening-add-and-subtract/INDEX.md).
- Open when SVE2 code adds or subtracts wide lanes and returns only the upper half of each result, as with `svaddhnb` and `svrsubhnt`. [SVE2: addition and subtraction that keep the high half](narrowing-add-and-subtract/INDEX.md).
- Open when SVE2 code averages two integer vectors or halves their difference without overflow, with `svhadd`, `svrhadd`, `svhsub` or `svhsubr`. [SVE2: halving addition and subtraction](halving-add-and-subtract/INDEX.md).
- Open when SVE2 code clamps integer results at the type's limits under a predicate, with `svqadd`, `svqsub`, `svsqadd` or `svqabs`. [SVE2: saturating addition, subtraction, negation and absolute value](saturating-arithmetic/INDEX.md).
- Open when SVE2 code multiplies into wider lanes, by an indexed lane, with saturation and doubling, as complex numbers or as polynomials. [SVE2: multiplication and multiply-accumulate](multiply/INDEX.md).
- Open when SVE2 code estimates 1/x or 1/sqrt(x) of `u32` lanes, or needs the integer logarithm of a float. [SVE2: reciprocal estimates and base 2 logarithm](math-functions/INDEX.md).
- Open when SVE2 code looks for elements that occur in another vector, counts equal lanes or reduces neighboring lanes to their extreme. [SVE2: matching, histograms and pairwise minimum or maximum](compare/INDEX.md).
- Open when SVE2 code converts the top elements between float widths, rounds to odd, narrows integers with saturation or widens them. [SVE2: widening and narrowing conversions](convert/INDEX.md).
- Open when SVE2 code shifts lanes and also rounds, saturates, narrows, widens, accumulates or inserts the shifted bits. [SVE2: saturating, rounding, narrowing and inserting shifts](shift/INDEX.md).
- Open when SVE2 code blends bits under a mask or combines two or three vectors with exclusive OR, as with `svbsl`, `sveor3` and `svxar`. [SVE2: bitwise select and exclusive OR](logic/INDEX.md).
- Open when SVE2 code moves chosen bits inside each lane by a mask, with `svbext`, `svbdep` or `svbgrp` and the `sve2-bitperm` feature. [SVE2: extracting, depositing and grouping bits](bit-permutation/INDEX.md).
- Open when SVE2 code looks up lanes in one or two table vectors, or widens the low or high half of a vector. [SVE2: table lookups and unpacking halves](shuffle/INDEX.md).
- Open when SVE2 code encrypts with AES or SM4 rounds or computes the SHA-3 rotate and exclusive OR step. [SVE2: AES, SM4 and SHA-3 instructions](cryptography/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
