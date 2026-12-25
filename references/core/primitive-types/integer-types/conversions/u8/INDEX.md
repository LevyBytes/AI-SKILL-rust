# `u8` conversion traits

- Open when checking whether a conversion between `u8` and another type exists at all. [`u8`: list of `From`, `TryFrom`, `FromStr` and cast trait impls](conversion-impls.md).
- Open when a value of `bool` becomes `u8`, or a `u8` becomes `u16`, `u32`, `u64`, `u128` or `usize` with `from` or `into`, which cannot fail. [`u8`: lossless `From` conversions from `bool` and into the unsigned types `u16` through `u128` and `usize`](from-bool-and-into-u16-u32-u64-u128-usize.md).
- Open when a `u8` becomes `f64`, `f128`, `char` or `AtomicU8` with `from` or `into`, which cannot fail. [`u8`: lossless `From` conversions into `f64`, `f128`, `char` and `AtomicU8`](into-f64-f128-char-atomic-u8.md).
- Open when a `u8` becomes `i16`, `i32`, `i64`, `i128`, `isize`, `f16` or `f32` with `from` or `into`, which cannot fail. [`u8`: lossless `From` conversions into the signed types `i16` through `i128`, `isize`, `f16` and `f32`](into-i16-i32-i64-i128-isize-f16-f32.md).
- Open when a value of `i8`, `i16`, `i32`, `i64` or `i128` becomes `u8`, or a `u8` becomes `i8` with `try_from` or `try_into` and may not fit. [`u8`: fallible `TryFrom` conversions from the signed types `i8` through `i128` and into `i8`](try-from-i8-i16-i32-i64-i128-and-into-i8.md).
- Open when a value of `u16`, `u32`, `u64` or `u128` becomes `u8`, or a `u8` becomes `bool` with `try_from` or `try_into` and may not fit. [`u8`: fallible `TryFrom` conversions from the unsigned types `u16` through `u128` and into `bool`](try-from-u16-u32-u64-u128-and-into-bool.md).
- Open when a value of `usize`, `isize` or `char` becomes `u8`, or a `u8` becomes `NonZero<u8>` with `try_from` or `try_into` and may not fit. [`u8`: fallible `TryFrom` conversions from `usize`, `isize` and `char` and into `NonZero<u8>`](try-from-usize-isize-char-and-into-non-zero.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
