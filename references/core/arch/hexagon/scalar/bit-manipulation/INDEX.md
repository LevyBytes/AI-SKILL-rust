# Hexagon scalar: bit fields, bit tests and bit counting

- Open when pulling a signed or unsigned field out of a register or pair, described by two immediates or by a register pair. [Hexagon scalar: reading a bit field with `extract` and `extractu`](extract-and-extractu.md).
- Open when replacing a field inside a register or pair, described by two immediates or by a register pair. [Hexagon scalar: writing a bit field with `insert`](insert.md).
- Open when switching a single bit on, off or over, at a position given by an immediate or a register. [Hexagon scalar: changing one bit with `setbit`, `clrbit` and `togglebit`](setbit-clrbit-and-togglebit.md).
- Open when a predicate should hold a single bit of a register, chosen by an immediate or another register. [Hexagon scalar: testing one bit with `tstbit` and `not_tstbit`](tstbit-and-not-tstbit.md).
- Open when a predicate should say whether the bits a mask names are set, or are clear, or the opposite of either. [Hexagon scalar: testing several bits with `bitsset`, `bitsclr`, `not_bitsset` and `not_bitsclr`](bitsset-bitsclr-and-negated-forms.md).
- Open when a register should hold a mask described by two 5-bit immediates on V66 or later. [Hexagon scalar: building a bit mask with `mask`](mask.md).
- Open when a register or pair needs its number of leading zeros, ones or equal bits, or its normalization amount. [Hexagon scalar: counting leading bits with `cl0`, `cl1`, `clb` and `normamt`](cl0-cl1-clb-and-normamt.md).
- Open when the `clb` result of a register or pair needs a signed 6-bit constant added in the same instruction. [Hexagon scalar: leading-bit count plus an immediate with `add_clb`](add-clb.md).
- Open when a register or pair needs its number of trailing zeros or ones. [Hexagon scalar: counting trailing bits with `ct0` and `ct1`](ct0-and-ct1.md).
- Open when a register pair needs the number of ones it holds. [Hexagon scalar: counting set bits with `popcount`](popcount.md).
- Open when two registers or two pairs should yield one parity value in a register. [Hexagon scalar: parity of two operands with `parity`](parity.md).
- Open when the first bit of a register or pair should become the last. [Hexagon scalar: reversing bit order with `brev`](brev.md).
- Open when the bits of a register pair should be mixed alternately, or separated again. [Hexagon scalar: interleaving bits with `interleave` and `deinterleave`](interleave-and-deinterleave.md).
- Open when one register should be divided into two words of a pair, at a position given by an immediate or a register. [Hexagon scalar: splitting a word at a bit position with `bitsplit`](bitsplit.md).
- Open when a field of one register should be placed into another to index a table of bytes, halfwords, words or doublewords. [Hexagon scalar: table indexes with `tableidxb`, `tableidxh`, `tableidxw` and `tableidxd`](tableidxb-tableidxh-tableidxw-and-tableidxd.md).
- Open when a shift register held in one pair advances with a second pair as the other operand. [Hexagon scalar: linear feedback shift step with `lfs`](lfs.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
