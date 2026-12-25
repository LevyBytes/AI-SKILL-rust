# NEON: comparisons and bit tests

- Open when D registers of floats, integers or `p8` are compared and a mask of the equal lanes is needed. [NEON `vceq`: equality of 64-bit vectors](vceq-compare-equal.md).
- Open when Q registers of floats, integers or `p8` are compared and a mask of the equal lanes is needed. [NEON `vceqq`: equality of 128-bit vectors](vceqq-compare-equal.md).
- Open when a mask must show the float or signed lanes where the first operand is larger than the second. [NEON `vcgt` and `vcgtq` for floats and signed integers: greater than](vcgt-floats-signed.md).
- Open when a mask must show the unsigned lanes where the first operand is larger than the second. [NEON `vcgt` and `vcgtq` for unsigned integers: greater than](vcgt-unsigned.md).
- Open when a mask must show the float or signed lanes where the first operand is at least the second. [NEON `vcge` and `vcgeq` for floats and signed integers: greater than or equal](vcge-floats-signed.md).
- Open when a mask must show the unsigned lanes where the first operand is at least the second. [NEON `vcge` and `vcgeq` for unsigned integers: greater than or equal](vcge-unsigned.md).
- Open when a mask must show the float or signed lanes where the first operand is smaller than the second. [NEON `vclt` and `vcltq` for floats and signed integers: less than](vclt-floats-signed.md).
- Open when a mask must show the unsigned lanes where the first operand is smaller than the second. [NEON `vclt` and `vcltq` for unsigned integers: less than](vclt-unsigned.md).
- Open when a mask must show the float or signed lanes where the first operand is at most the second. [NEON `vcle` and `vcleq` for floats and signed integers: less than or equal](vcle-floats-signed.md).
- Open when a mask must show the unsigned lanes where the first operand is at most the second. [NEON `vcle` and `vcleq` for unsigned integers: less than or equal](vcle-unsigned.md).
- Open when half-precision lanes are classified by sign without a zero vector as operand. [NEON `vcgez`, `vcgtz`, `vclez` and `vcltz` for `f16`: comparison with zero](vcgez-vcgtz-vclez-vcltz-f16-with-zero.md).
- Open when float lanes are tested for a larger or equal absolute value than another vector. [NEON `vcage` and `vcagt`: comparing magnitudes, greater](vcage-and-vcagt-absolute-greater.md).
- Open when float lanes are tested for staying within an absolute bound. [NEON `vcale` and `vcalt`: comparing magnitudes, less](vcale-and-vcalt-absolute-less.md).
- Open when a mask must show the signed or polynomial lanes where two vectors share a set bit. [NEON `vtst` and `vtstq` for signed integers and polynomials: testing bits](vtst-signed-and-polynomials.md).
- Open when a mask must show the unsigned lanes where two vectors share a set bit. [NEON `vtst` and `vtstq` for unsigned integers: testing bits](vtst-unsigned.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
