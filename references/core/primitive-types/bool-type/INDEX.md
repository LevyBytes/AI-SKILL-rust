# Primitive type `bool`

- Open when combining conditions with `&`, `|` and `!`, or casting one to 1 or 0 with `as`. [Primitive type `bool`: values, operators and casts to integers](bool-type.md).
- Open when turning a condition into an `Option`, with the value computed lazily or beforehand. [`bool`: `then` and `then_some`](then-and-then-some.md).
- Open when turning a condition into a `Result`, with the error computed lazily or beforehand. [`bool`: `ok_or` and `ok_or_else`](ok-or-and-ok-or-else.md).
- Open when flipping a flag in place. [`bool`: `toggle`](toggle.md).
- Open when converting a condition to 0 or 1 in an unsigned integer without `as`. [`bool`: `From<bool>` for `u8`, `u16`, `u32` and `u64`](from-bool-for-u8-u16-u32-and-u64.md).
- Open when converting a condition to 0 or 1 in the widest unsigned type, an index type or a small signed type. [`bool`: `From<bool>` for `u128`, `usize`, `i8` and `i16`](from-bool-for-u128-usize-i8-and-i16.md).
- Open when converting a condition to 0 or 1 in a signed integer of 32 bits or more. [`bool`: `From<bool>` for `i32`, `i64`, `i128` and `isize`](from-bool-for-i32-i64-i128-and-isize.md).
- Open when converting a condition to 0.0 or 1.0 without `as`. [`bool`: `From<bool>` for `f16`, `f32` and `f64`](from-bool-for-f16-f32-and-f64.md).
- Open when wrapping a flag in an atomic, or converting it to the widest float. [`bool`: `From<bool>` for `f128` and `AtomicBool`](from-bool-for-f128-and-atomic-bool.md).
- Open when decoding a flag from an unsigned integer that must be 0 or 1. [`bool`: `TryFrom<u128>`, `TryFrom<u64>`, `TryFrom<u32>` and `TryFrom<u16>`](try-from-u128-u64-u32-and-u16.md).
- Open when decoding a flag from a byte or a signed integer of 32 bits or more that must be 0 or 1. [`bool`: `TryFrom<u8>`, `TryFrom<i128>`, `TryFrom<i64>` and `TryFrom<i32>`](try-from-u8-i128-i64-and-i32.md).
- Open when decoding a flag from a small signed integer that must be 0 or 1. [`bool`: `TryFrom<i16>` and `TryFrom<i8>`](try-from-i16-and-i8.md).
- Open when asking for the starting value of a `bool`, or whether it works with `Atomic<T>` or random sampling. [`bool`: `Default`, `Distribution<bool>`, `AtomicPrimitive` and `DisjointBitOr`](default-distribution-and-atomic-primitive-impls.md).
- Open when calling `parse::<bool>()`, which accepts only `true` and `false`. [`bool`: parsing with `FromStr`](impl-from-str.md).
- Open when a bound needs `Not`, `BitAnd`, `Ord`, `Hash` or `Display` for a `bool`, or when applying one to a SIMD `Mask`. [Traits implemented by `bool`: bitwise operators, conversion, comparison and formatting](bitwise-conversion-and-comparison-impls.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
