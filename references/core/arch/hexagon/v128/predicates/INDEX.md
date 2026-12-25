# HVX 128-byte vector: making and using `HvxVectorPred` masks

- Open when an `i32` should be turned into an `HvxVectorPred`. [HVX 128-byte vector: making a mask from a scalar with `vsetq` and `vsetq2`](vsetq-and-vsetq2.md).
- Open when joining the results of several vector compares, including the forms that complement the second operand. [HVX 128-byte vector: logic on masks with `Q6_Q_and_QQ`, `Q6_Q_or_QQ`, `Q6_Q_xor_QQ` and `Q6_Q_not_Q`](and-or-xor-and-not.md).
- Open when lanes come from one of two vectors depending on a predicate, or two vectors are swapped under one into a pair. [HVX 128-byte vector: selecting by mask with `vmux` and `vswap`](vmux-and-vswap.md).
- Open when a vector should be added only in the byte, halfword or word lanes a predicate marks, or only in the unmarked ones. [HVX 128-byte vector: adding lanes under a mask with `condacc`](condacc.md).
- Open when a vector should be subtracted only in the byte, halfword or word lanes a predicate marks, or only in the unmarked ones. [HVX 128-byte vector: subtracting lanes under a mask with `condnac`](condnac.md).
- Open when each byte, halfword or word lane should hold a running total over the bits of a predicate. [HVX 128-byte vector: prefix sum of a mask with `prefixsum`](prefixsum.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
