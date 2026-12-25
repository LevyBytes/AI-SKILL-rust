# `std::simd::num::SimdFloat` trait, with its methods

- Open when generic code is bounded on float vectors and must name the element or comparison mask type. [`SimdFloat` trait with its `Mask` and `Scalar` types](simd-float-trait-with-mask-and-scalar.md).
- Open when the raw IEEE representation of float lanes is inspected or edited. [`SimdFloat`: `to_bits` and `from_bits` with the `Bits` type](to-bits-and-from-bits.md).
- Open when float lanes become integers or another float width, saturating or without a range check. [`SimdFloat`: converting with `cast` and `to_int_unchecked`](cast-and-to-int-unchecked.md).
- Open when the sign bit of float lanes is dropped, tested, extracted or transferred. [`SimdFloat`: `abs`, `signum`, `copysign`, `is_sign_positive` and `is_sign_negative`](sign-and-magnitude.md).
- Open when every float lane is replaced by one divided by it. [`SimdFloat`: `recip`](recip.md).
- Open when lanes hold angles in the wrong unit. [`SimdFloat`: `to_degrees` and `to_radians`](to-degrees-and-to-radians.md).
- Open when lanes with special float values must be found or masked out. [`SimdFloat`: `is_nan`, `is_infinite`, `is_finite`, `is_subnormal` and `is_normal`](classifying-nan-infinite-and-normal.md).
- Open when float lanes are limited against another vector or an interval, with attention to NaN. [`SimdFloat`: `simd_min`, `simd_max` and `simd_clamp`](simd-min-simd-max-and-simd-clamp.md).
- Open when all float lanes are added or multiplied into one scalar. [`SimdFloat`: `reduce_sum` and `reduce_product`](reduce-sum-and-reduce-product.md).
- Open when the extreme lane of a float vector is wanted, also when some lanes are NaN or zeros differ in sign. [`SimdFloat`: `reduce_max` and `reduce_min`](reduce-max-and-reduce-min.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
