# `u128` conversion traits

- Open when checking whether a conversion between `u128` and another type exists at all. [`u128`: list of `From`, `TryFrom`, `FromStr` and cast trait impls](conversion-impls.md).
- Open when a value of `bool`, `u8`, `u16`, `u32` or `u64` becomes `u128` with `from` or `into`, which cannot fail. [`u128`: lossless `From` conversions from `bool` and the unsigned types `u8` through `u64`](from-bool-u8-u16-u32-u64.md).
- Open when a value of `char` or `Ipv6Addr` becomes `u128`, or a `u128` becomes `Ipv6Addr` or `AtomicU128` with `from` or `into`, which cannot fail. [`u128`: lossless `From` conversions from `char` and `Ipv6Addr` and into `Ipv6Addr` and `AtomicU128`](from-char-ipv6-addr-and-into-ipv6-addr-atomic-u128.md).
- Open when a value of `i8`, `i16`, `i32`, `i64` or `i128` becomes `u128` with `try_from` or `try_into` and may not fit. [`u128`: fallible `TryFrom` conversions from the signed types `i8` through `i128`](try-from-i8-i16-i32-i64-i128.md).
- Open when a value of `usize` or `isize` becomes `u128`, or a `u128` becomes `usize`, `isize` or `NonZero<u128>` with `try_from` or `try_into` and may not fit. [`u128`: fallible `TryFrom` conversions from `usize` and `isize` and into `usize`, `isize` and `NonZero<u128>`](try-from-usize-isize-and-into-usize-isize-non-zero.md).
- Open when a `u128` becomes `bool`, `u8`, `u16`, `u32` or `u64` with `try_from` or `try_into` and may not fit. [`u128`: fallible `TryFrom` conversions into `bool` and the unsigned types `u8` through `u64`](try-into-bool-u8-u16-u32-u64.md).
- Open when a `u128` becomes `i8`, `i16`, `i32`, `i64` or `i128` with `try_from` or `try_into` and may not fit. [`u128`: fallible `TryFrom` conversions into the signed types `i8` through `i128`](try-into-i8-i16-i32-i64-i128.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
