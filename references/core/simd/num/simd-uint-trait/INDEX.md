# `std::simd::num::SimdUint` trait, with its methods

- Open when generic code is bounded on unsigned integer vectors and must name the element type. [`SimdUint` trait with its `Scalar` type](simd-uint-trait-with-scalar.md).
- Open when unsigned lanes change to another integer width, sign or float type with the wrapping rules of `as`. [`SimdUint`: converting lanes with `cast`](cast.md).
- Open when sums or differences of unsigned lanes should stop at the limits, wrap, or give the distance of two values. [`SimdUint`: arithmetic with `wrapping_neg`, `saturating_add`, `saturating_sub` and `abs_diff`](wrapping-neg-saturating-add-sub-and-abs-diff.md).
- Open when all lanes of an unsigned vector should become one number. [`SimdUint`: reductions with `reduce_sum`, `reduce_product`, `reduce_max`, `reduce_min`, `reduce_and`, `reduce_or` and `reduce_xor`](reductions-sum-product-max-min-and-bitwise.md).
- Open when changing the byte or bit order of unsigned lanes, or counting their set, leading or trailing bits. [`SimdUint`: bits with `swap_bytes`, `reverse_bits`, `count_ones`, `leading_zeros`, `trailing_zeros` and the other counts](bits-swap-bytes-reverse-and-counting.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
