# `u16` conversion traits

- Open when checking whether a conversion between `u16` and another type exists at all. [`u16`: list of `From`, `TryFrom`, `FromStr` and cast trait impls](conversion-impls.md).
- Open when a value of `bool` or `u8` becomes `u16`, or a `u16` becomes `u32`, `u64`, `u128` or `i32` with `from` or `into`, which cannot fail. [`u16`: lossless `From` conversions from `bool` and `u8` and into the unsigned types `u32` through `u128` and `i32`](from-bool-u8-and-into-u32-u64-u128-i32.md).
- Open when a `u16` becomes `i64`, `i128`, `usize`, `f32`, `f64`, `f128` or `AtomicU16` with `from` or `into`, which cannot fail. [`u16`: lossless `From` conversions into `i64`, `i128`, `usize`, `f32`, `f64`, `f128` and `AtomicU16`](into-i64-i128-usize-f32-f64-f128-atomic-u16.md).
- Open when a value of `i8`, `i16`, `i32`, `i64` or `i128` becomes `u16`, or a `u16` becomes `i16` with `try_from` or `try_into` and may not fit. [`u16`: fallible `TryFrom` conversions from the signed types `i8` through `i128` and into `i16`](try-from-i8-i16-i32-i64-i128-and-into-i16.md).
- Open when a value of `u32`, `u64` or `u128` becomes `u16`, or a `u16` becomes `bool`, `u8` or `i8` with `try_from` or `try_into` and may not fit. [`u16`: fallible `TryFrom` conversions from the unsigned types `u32` through `u128` and into `bool`, `u8` and `i8`](try-from-u32-u64-u128-and-into-bool-u8-i8.md).
- Open when a value of `usize`, `isize` or `char` becomes `u16`, or a `u16` becomes `isize` or `NonZero<u16>` with `try_from` or `try_into` and may not fit. [`u16`: fallible `TryFrom` conversions from `usize`, `isize` and `char` and into `isize` and `NonZero<u16>`](try-from-usize-isize-char-and-into-isize-non-zero.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
