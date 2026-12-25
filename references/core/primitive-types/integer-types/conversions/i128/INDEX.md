# `i128` conversion traits

- Open when checking whether a conversion between `i128` and another type exists at all. [`i128`: list of `From`, `TryFrom`, `FromStr` and cast trait impls](conversion-impls.md).
- Open when a value of `bool`, `i8`, `i16`, `i32` or `i64` becomes `i128` with `from` or `into`, which cannot fail. [`i128`: lossless `From` conversions from `bool` and the signed types `i8` through `i64`](from-bool-i8-i16-i32-i64.md).
- Open when a value of `u8`, `u16`, `u32` or `u64` becomes `i128`, or an `i128` becomes `AtomicI128` with `from` or `into`, which cannot fail. [`i128`: lossless `From` conversions from the unsigned types `u8` through `u64` and into `AtomicI128`](from-u8-u16-u32-u64-and-into-atomic-i128.md).
- Open when a value of `u128` becomes `i128`, or an `i128` becomes `u8`, `u16`, `u32`, `u64` or `u128` with `try_from` or `try_into` and may not fit. [`i128`: fallible `TryFrom` conversions from `u128` and into the unsigned types `u8` through `u128`](try-from-u128-and-into-u8-u16-u32-u64-u128.md).
- Open when a value of `usize` or `isize` becomes `i128`, or an `i128` becomes `usize`, `isize` or `NonZero<i128>` with `try_from` or `try_into` and may not fit. [`i128`: fallible `TryFrom` conversions from `usize` and `isize` and into `usize`, `isize` and `NonZero<i128>`](try-from-usize-isize-and-into-usize-isize-non-zero.md).
- Open when an `i128` becomes `bool`, `i8`, `i16`, `i32` or `i64` with `try_from` or `try_into` and may not fit. [`i128`: fallible `TryFrom` conversions into `bool` and the signed types `i8` through `i64`](try-into-bool-i8-i16-i32-i64.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
