# `usize` conversion traits

- Open when checking whether a conversion between `usize` and another type exists at all. [`usize`: list of `From`, `TryFrom`, `FromStr` and cast trait impls](conversion-impls.md).
- Open when a value of `bool`, `u8` or `u16` becomes `usize`, or a `usize` becomes `AtomicUsize` with `from` or `into`, which cannot fail. [`usize`: lossless `From` conversions from `bool`, `u8` and `u16` and into `AtomicUsize`](from-bool-u8-u16-and-into-atomic-usize.md).
- Open when a value of `i64`, `i128` or `char` becomes `usize`, or when making a `NonZero<usize>` with an error for zero. [`usize`: fallible `TryFrom` conversions from `i64`, `i128` and `char` and into `NonZero<usize>`](try-from-i64-i128-char-and-into-non-zero.md).
- Open when a value of `isize` becomes `usize`, or a `usize` becomes `isize`, `u8`, `u16`, `u32` or `u64` with `try_from` or `try_into` and may not fit. [`usize`: fallible `TryFrom` conversions from `isize` and into `isize` and the unsigned types `u8` through `u64`](try-from-isize-and-into-isize-u8-u16-u32-u64.md).
- Open when a value of `u32`, `u64`, `u128`, `i8`, `i16` or `i32` becomes `usize` with `try_from` or `try_into` and may not fit. [`usize`: fallible `TryFrom` conversions from the unsigned types `u32` through `u128` and the signed types `i8` through `i32`](try-from-u32-u64-u128-i8-i16-i32.md).
- Open when a `usize` becomes `u128`, `i8`, `i16`, `i32`, `i64` or `i128` with `try_from` or `try_into` and may not fit. [`usize`: fallible `TryFrom` conversions into `u128` and the signed types `i8` through `i128`](try-into-u128-i8-i16-i32-i64-i128.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
