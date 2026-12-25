# s390x vector bitwise logic and bit counting

- Open when combining vectors bit by bit, with or without a complement, or picking bits from two vectors through a mask. [s390x bitwise logic: `vec_and`, `vec_or`, `vec_xor`, `vec_nand`, `vec_nor`, `vec_eqv`, `vec_andc`, `vec_orc` and `vec_sel`](bitwise-logic-and-vec-sel.md).
- Open when counting zeros or set bits, checking which bits of a mask are set, or gathering chosen bits. [s390x bit inspection: `vec_cntlz`, `vec_cnttz`, `vec_popcnt`, `vec_test_mask` and `vec_bperm_u128`](bit-counts-mask-tests-and-vec-bperm-u128.md).
- Open when a vector needs whole bytes set by a 16-bit pattern, or the same range of ones in every lane. [s390x mask constants: `vec_genmask` and `vec_genmasks_8`, `_16`, `_32` and `_64`](vec-genmask-and-vec-genmasks.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
