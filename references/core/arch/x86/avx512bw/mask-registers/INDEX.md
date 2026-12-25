# AVX-512BW: operations on `__mmask32` and `__mmask64`

- Open when 32-bit or 64-bit masks are saved to memory or read back from it. [AVX-512BW: `_load_mask32`, `_load_mask64`, `_store_mask32` and `_store_mask64`](load-mask-and-store-mask-for-mask32-and-mask64.md).
- Open when a `__mmask32` must become a `u32`, or an integer must become a mask. [AVX-512BW: `_cvtmask32_u32` and `_cvtu32_mask32`](cvtmask32-u32-and-cvtu32-mask32.md).
- Open when the most significant bit of every 8-bit or 16-bit element is collected into a mask. [AVX-512BW: `movepi8_mask` and `movepi16_mask`, sign bits to a mask](movepi8-mask-and-movepi16-mask.md).
- Open when each mask bit must become an 8-bit or 16-bit element of all ones or all zeros. [AVX-512BW: `movm_epi8` and `movm_epi16`, a mask to a vector](movm-epi8-and-movm-epi16.md).
- Open when `__mmask32` comparison results are combined, excluded, inverted or checked for agreement. [AVX-512BW: `_kand_mask32`, `_kandn_mask32`, `_knot_mask32`, `_kor_mask32`, `_kxnor_mask32` and `_kxor_mask32`, bitwise logic](kand-kandn-knot-kor-kxnor-and-kxor-mask32.md).
- Open when `__mmask64` comparison results are combined, excluded, inverted or checked for agreement. [AVX-512BW: `_kand_mask64`, `_kandn_mask64`, `_knot_mask64`, `_kor_mask64`, `_kxnor_mask64` and `_kxor_mask64`, bitwise logic](kand-kandn-knot-kor-kxnor-and-kxor-mask64.md).
- Open when code branches on whether a mask, or the OR of two masks, is all zeros or all ones. [AVX-512BW: `_kortest`, `_kortestz` and `_kortestc` for `mask32` and `mask64`, OR tests of two masks](kortest-kortestz-and-kortestc-mask32-and-mask64.md).
- Open when code branches on whether two masks share no set bit, or whether one mask covers the other. [AVX-512BW: `_ktest`, `_ktestz` and `_ktestc` for `mask32` and `mask64`, AND tests of two masks](ktest-ktestz-and-ktestc-mask32-and-mask64.md).
- Open when mask bits move left or right by a constant count while zeros are shifted in. [AVX-512BW: `_kshiftli` and `_kshiftri` for `mask32` and `mask64`, mask shifts](kshiftli-and-kshiftri-mask32-and-mask64.md).
- Open when two 16-bit masks are concatenated into a 32-bit mask, or two 32-bit masks into a 64-bit mask. [AVX-512BW: `_mm512_kunpackw` and `_mm512_kunpackd`, one mask from two halves](kunpackw-and-kunpackd.md).
- Open when two 32-bit or 64-bit masks are added as if they were integers. [AVX-512BW: `_kadd_mask32` and `_kadd_mask64`, addition of masks](kadd-mask32-and-mask64.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
