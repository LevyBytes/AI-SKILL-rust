# `i32` conversion traits

- Open when checking whether a conversion between `i32` and another type exists at all. [`i32`: list of `From`, `TryFrom`, `FromStr` and cast trait impls](conversion-impls.md).
- Open when a value of `bool`, `i8` or `i16` becomes `i32`, or an `i32` becomes `i64` or `i128` with `from` or `into`, which cannot fail. [`i32`: lossless `From` conversions from `bool`, `i8` and `i16` and into `i64` and `i128`](from-bool-i8-i16-and-into-i64-i128.md).
- Open when a value of `u8` or `u16` becomes `i32`, or an `i32` becomes `f64`, `f128` or `AtomicI32` with `from` or `into`, which cannot fail. [`i32`: lossless `From` conversions from `u8` and `u16` and into `f64`, `f128` and `AtomicI32`](from-u8-u16-and-into-f64-f128-atomic-i32.md).
- Open when a value of `i64`, `i128` or `u32` becomes `i32`, or an `i32` becomes `bool`, `i8` or `i16` with `try_from` or `try_into` and may not fit. [`i32`: fallible `TryFrom` conversions from `i64`, `i128` and `u32` and into `bool`, `i8` and `i16`](try-from-i64-i128-u32-and-into-bool-i8-i16.md).
- Open when a value of `u64` or `u128` becomes `i32`, or an `i32` becomes `u8`, `u16`, `u32` or `u64` with `try_from` or `try_into` and may not fit. [`i32`: fallible `TryFrom` conversions from `u64` and `u128` and into the unsigned types `u8` through `u64`](try-from-u64-u128-and-into-u8-u16-u32-u64.md).
- Open when a value of `usize` or `isize` becomes `i32`, or an `i32` becomes `u128`, `usize`, `isize` or `NonZero<i32>` with `try_from` or `try_into` and may not fit. [`i32`: fallible `TryFrom` conversions from `usize` and `isize` and into `u128`, `usize`, `isize` and `NonZero<i32>`](try-from-usize-isize-and-into-u128-usize-isize-non-zero.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
