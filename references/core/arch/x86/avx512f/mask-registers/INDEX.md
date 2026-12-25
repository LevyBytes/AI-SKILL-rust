# AVX-512F: operations on `__mmask16` masks

- Open when lanes must meet two conditions, or meet one and fail the other, or when a selection is turned around. [AVX-512F: AND, inverted AND and NOT of masks with `_kand_mask16`, `_kandn_mask16` and `_knot_mask16`](kand-kandn-and-knot.md).
- Open when lanes may meet either of two conditions, or when marking where two selections differ or agree. [AVX-512F: OR, XOR and XNOR of masks with `_kor_mask16`, `_kxor_mask16` and `_kxnor_mask16`](kor-kxor-and-kxnor.md).
- Open when code branches on whether no lane or every lane met a condition. [AVX-512F: testing masks for all zeros or all ones with `_kortest_mask16_u8`, `_kortestz_mask16_u8` and `_kortestc_mask16_u8`](kortest-kortestz-and-kortestc.md).
- Open when mask bits must move to lower or higher lane positions by a constant. [AVX-512F: shifting a mask with `_kshiftli_mask16` and `_kshiftri_mask16`](kshiftli-and-kshiftri.md).
- Open when two 8-lane selections become one 16-bit `__mmask16`. [AVX-512F: building a mask from 8 bits of each of two masks with `_mm512_kunpackb`](kunpackb.md).
- Open when lane bits pass between a `__mmask16` and an `i32` or `u32`, or are copied to another mask. [AVX-512F: converting masks to and from integers with `_mm512_int2mask`, `_mm512_mask2int`, `_cvtmask16_u32`, `_cvtu32_mask16` and `_mm512_kmov`](int2mask-mask2int-and-cvtmask16-u32.md).
- Open when a `__mmask16` is kept in memory and read back through a pointer. [AVX-512F: loading and storing a mask with `_load_mask16` and `_store_mask16`](load-mask16-and-store-mask16.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
