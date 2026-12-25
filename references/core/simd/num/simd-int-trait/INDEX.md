# `std::simd::num::SimdInt` trait, with its methods

- Open when generic code is bounded on signed integer vectors and must name the element, mask or unsigned type. [`SimdInt` trait with its `Mask`, `Scalar` and `Unsigned` types](simd-int-trait-with-associated-types.md).
- Open when signed lanes change to another integer width, sign or float type with the wrapping rules of `as`. [`SimdInt`: converting lanes with `cast`](cast.md).
- Open when signed lanes should stop at `MIN` or `MAX` instead of wrapping. [`SimdInt`: `saturating_add` and `saturating_sub`](saturating-add-and-saturating-sub.md).
- Open when negative lanes must become positive and `MIN` either wraps or saturates. [`SimdInt`: `abs` and `saturating_abs`](abs-and-saturating-abs.md).
- Open when the distance between signed lanes is needed. [`SimdInt`: `abs_diff`](abs-diff.md).
- Open when signed lanes are negated and `MIN` should become `MAX`. [`SimdInt`: `saturating_neg`](saturating-neg.md).
- Open when a mask or a vector of `-1`, `0` and `1` should tell the sign of each lane. [`SimdInt`: `is_positive`, `is_negative` and `signum`](is-positive-is-negative-and-signum.md).
- Open when all signed lanes are added or multiplied into one wrapping scalar. [`SimdInt`: `reduce_sum` and `reduce_product`](reduce-sum-and-reduce-product.md).
- Open when the largest or smallest signed lane is wanted as a scalar. [`SimdInt`: `reduce_max` and `reduce_min`](reduce-max-and-reduce-min.md).
- Open when the bits of all signed lanes are merged into one integer. [`SimdInt`: `reduce_and`, `reduce_or` and `reduce_xor`](reduce-and-reduce-or-and-reduce-xor.md).
- Open when endianness or bit order must change inside each signed lane. [`SimdInt`: `swap_bytes` and `reverse_bits`](swap-bytes-and-reverse-bits.md).
- Open when set or unset bits are counted in each signed lane. [`SimdInt`: `count_ones`, `count_zeros`, `leading_zeros`, `trailing_zeros`, `leading_ones` and `trailing_ones`](counting-ones-and-zeros.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
