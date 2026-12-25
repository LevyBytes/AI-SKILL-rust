# Integer types

Each method has one page for all types, written out for `i64`, or for `u64` where the types differ.

- Open when integer code adds, subtracts, multiplies or negates and must decide what overflow does. [Integer addition, subtraction, multiplication and negation](arithmetic/INDEX.md).
- Open when signed integer code tests a sign, removes it or limits a magnitude. [Signed integer sign and absolute value](sign-and-absolute-value/INDEX.md).
- Open when integer code divides: rounding, remainders, exact division, multiples, zero divisors. [Integer division and remainder](division/INDEX.md).
- Open when integer code shifts left or right and the amount may reach the bit width. [Integer shifts](shifts/INDEX.md).
- Open when integer code counts, finds, rotates, reverses or masks bits. [Integer bit operations](bit-operations/INDEX.md).
- Open when integer code raises to a power, takes a square root or a logarithm. [Integer powers, roots and logarithms](powers-roots-and-logarithms/INDEX.md).
- Open when integer values are read from or written to bytes in big, little or native order. [Integer byte order and byte arrays](byte-order/INDEX.md).
- Open when integer values change type: casts, truncation, widening, `From` and `TryFrom`. [Integer conversions to and from other types](conversions/INDEX.md).
- Open when text or digits become an integer, or an integer becomes text. [Integer parsing and formatting](parsing-and-formatting/INDEX.md).
- Open when a byte is classified, compared, escaped or changed in case as an ASCII character. [`u8` ASCII methods](ascii/INDEX.md).
- Open when a generic or derived default gives an integer its starting value. [Integer types: the default value 0 with `Default`](default.md).
- Open when a generic bound asks `i8`, `i16`, `i32` or `i64` for `Hash`, `Ord`, `Copy`, `Display`, `Step` or `Sum`. [Integer types: comparison, formatting, iterator and marker traits of `i8`, `i16`, `i32` and `i64`](implemented-traits-i8-to-i64.md).
- Open when a generic bound asks `i128` or `isize` for `Hash`, `Ord`, `Copy`, `Display`, `Step` or `Sum`. [Integer types: comparison, formatting, iterator and marker traits of `i128` and `isize`](implemented-traits-i128-to-isize.md).
- Open when a generic bound asks `u8`, `u16` or `u32` for `Hash`, `Ord`, `Copy`, `Display`, `Step` or `Sum`. [Integer types: comparison, formatting, iterator and marker traits of `u8`, `u16` and `u32`](implemented-traits-u8-to-u32.md).
- Open when a generic bound asks `u64` for `Hash`, `Ord`, `Copy`, `Display`, `Step` or `Sum`. [Integer types: comparison, formatting, iterator and marker traits of `u64`](implemented-traits-u64.md).
- Open when a generic bound asks `u128` for `Hash`, `Ord`, `Copy`, `Display`, `Step` or `Sum`. [Integer types: comparison, formatting, iterator and marker traits of `u128`](implemented-traits-u128.md).
- Open when a generic bound asks `usize` for `Hash`, `Ord`, `Copy`, `Display`, `Step` or `Sum`. [Integer types: comparison, formatting, iterator and marker traits of `usize`](implemented-traits-usize.md).
- Open when sampling an unbiased number between two limits, or when the timing of a sample could leak it. [Integer types: random values from a `RangeInclusive` with `Distribution`](random-values-with-distribution.md).
- Open when asking how wide a signed integer type is, such as `isize` on a 32-bit or 64-bit target. [The signed integer types `i8` to `isize`](signed-types.md).
- Open when asking how wide an unsigned integer type is, such as `usize` on a 32-bit or 64-bit target. [The unsigned integer types `u8` to `usize`](unsigned-types.md).
- Open when code needs the smallest value an integer type can hold. [Integer types: the smallest value `MIN`](min.md).
- Open when an example of `MIN` with values of `i8`, `i16`, `i32`, `i64`, `i128`, `isize`, `u8`, `u16`, `u32`, `u64`, `u128` or `usize` is needed. [Integer types: examples of `MIN` for `i8`, `i16`, `i32`, `i64`, `i128`, `isize`, `u8`, `u16`, `u32`, `u64`, `u128` and `usize`](min-examples.md).
- Open when code needs the largest value an integer type can hold. [Integer types: the largest value `MAX`](max.md).
- Open when an example of `MAX` with values of `i8`, `i16`, `i32`, `i64`, `i128`, `isize`, `u8`, `u16`, `u32`, `u64`, `u128` or `usize` is needed. [Integer types: examples of `MAX` for `i8`, `i16`, `i32`, `i64`, `i128`, `isize`, `u8`, `u16`, `u32`, `u64`, `u128` and `usize`](max-examples.md).
- Open when code needs the size of an integer type in bits. [Integer types: the width `BITS`](bits.md).
- Open when an example of `BITS` with values of `i8`, `i16`, `i32`, `i64`, `i128`, `isize`, `u8`, `u16`, `u32`, `u64`, `u128` or `usize` is needed. [Integer types: examples of `BITS` for `i8`, `i16`, `i32`, `i64`, `i128`, `isize`, `u8`, `u16`, `u32`, `u64`, `u128` and `usize`](bits-examples.md).
- Open when old code calls `min_value` and needs the replacement. [Integer types: deprecated `min_value`](min-value.md).
- Open when old code calls `max_value` and needs the replacement. [Integer types: deprecated `max_value`](max-value.md).
- Open when an `i128` or `u128` crosses an FFI boundary, or when C code uses `_BitInt(128)` instead. [`i128`: the type and its ABI compatibility with C `__int128`](c-abi-compatibility.md).
- Open when decoding UTF-16 and a code unit may be half of a pair. [`u16`: detecting UTF-16 surrogates with `is_utf16_surrogate`](is-utf16-surrogate.md).
- Open when a generic index parameter must accept `usize`, or when checking that a position out of bounds panics. [`usize`: `SliceIndex`, indexing a slice by position](slice-index.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
