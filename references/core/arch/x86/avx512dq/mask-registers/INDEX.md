# AVX-512DQ: operations on `__mmask8`, and `__mmask16` addition and tests

- Open when an 8-bit mask is read from memory or written to it. [AVX-512DQ: `_load_mask8` and `_store_mask8`](load-mask8-and-store-mask8.md).
- Open when a `__mmask8` must become a `u32`, or an integer must become an 8-bit mask. [AVX-512DQ: `_cvtmask8_u32` and `_cvtu32_mask8`](cvtmask8-u32-and-cvtu32-mask8.md).
- Open when the most significant bit of every 32-bit or 64-bit element is collected into a mask. [AVX-512DQ: `movepi32_mask` and `movepi64_mask`, sign bits to a mask](movepi32-mask-and-movepi64-mask.md).
- Open when each mask bit must become a 32-bit or 64-bit element of all ones or all zeros. [AVX-512DQ: `movm_epi32` and `movm_epi64`, a mask to a vector](movm-epi32-and-movm-epi64.md).
- Open when `__mmask8` comparison results are combined, excluded, inverted or checked for agreement. [AVX-512DQ: `_kand_mask8`, `_kandn_mask8`, `_knot_mask8`, `_kor_mask8`, `_kxnor_mask8` and `_kxor_mask8`, bitwise logic](kand-kandn-knot-kor-kxnor-and-kxor-mask8.md).
- Open when code branches on whether an 8-bit mask, or the OR of two, is all zeros or all ones. [AVX-512DQ: `_kortest_mask8_u8`, `_kortestz_mask8_u8` and `_kortestc_mask8_u8`, OR tests of two masks](kortest-kortestz-and-kortestc-mask8.md).
- Open when code branches on whether two 8-bit masks share no set bit, or whether one covers the other. [AVX-512DQ: `_ktest_mask8_u8`, `_ktestz_mask8_u8` and `_ktestc_mask8_u8`, AND tests of two masks](ktest-ktestz-and-ktestc-mask8.md).
- Open when code branches on whether two 16-bit masks share no set bit, or whether one covers the other. [AVX-512DQ: `_ktest_mask16_u8`, `_ktestz_mask16_u8` and `_ktestc_mask16_u8`, AND tests of two masks](ktest-ktestz-and-ktestc-mask16.md).
- Open when the bits of an 8-bit mask move left or right by a constant count while zeros are shifted in. [AVX-512DQ: `_kshiftli_mask8` and `_kshiftri_mask8`, mask shifts](kshiftli-and-kshiftri-mask8.md).
- Open when two 8-bit or 16-bit masks are added as if they were integers. [AVX-512DQ: `_kadd_mask8` and `_kadd_mask16`, addition of masks](kadd-mask8-and-mask16.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
