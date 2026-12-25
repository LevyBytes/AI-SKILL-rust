# `i8` conversion traits

- Open when checking whether a conversion between `i8` and another type exists at all. [`i8`: list of `From`, `TryFrom`, `FromStr` and cast trait impls](conversion-impls.md).
- Open when a value of `bool` becomes `i8`, or an `i8` becomes `i16`, `i32`, `i64` or `i128` with `from` or `into`, which cannot fail. [`i8`: lossless `From` conversions from `bool` and into the signed types `i16` through `i128`](from-bool-and-into-i16-i32-i64-i128.md).
- Open when an `i8` becomes `isize`, `f16`, `f32`, `f64`, `f128` or `AtomicI8` with `from` or `into`, which cannot fail. [`i8`: lossless `From` conversions into `isize`, `f16`, `f32`, `f64`, `f128` and `AtomicI8`](into-isize-f16-f32-f64-f128-atomic-i8.md).
- Open when a value of `i128`, `u8`, `u16`, `u32` or `u64` becomes `i8` with `try_from` or `try_into` and may not fit. [`i8`: fallible `TryFrom` conversions from `i128` and the unsigned types `u8` through `u64`](try-from-i128-u8-u16-u32-u64.md).
- Open when a value of `i16`, `i32` or `i64` becomes `i8`, or an `i8` becomes `bool` with `try_from` or `try_into` and may not fit. [`i8`: fallible `TryFrom` conversions from the signed types `i16` through `i64` and into `bool`](try-from-i16-i32-i64-and-into-bool.md).
- Open when a value of `u128` becomes `i8`, or an `i8` becomes `u8`, `u16`, `u32` or `u64` with `try_from` or `try_into` and may not fit. [`i8`: fallible `TryFrom` conversions from `u128` and into the unsigned types `u8` through `u64`](try-from-u128-and-into-u8-u16-u32-u64.md).
- Open when a value of `usize` or `isize` becomes `i8`, or an `i8` becomes `u128`, `usize` or `NonZero<i8>` with `try_from` or `try_into` and may not fit. [`i8`: fallible `TryFrom` conversions from `usize` and `isize` and into `u128`, `usize` and `NonZero<i8>`](try-from-usize-isize-and-into-u128-usize-non-zero.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
