# `Wrapping` integers: methods

Each method has one page for all types, written out for `i64`, or for `u64` where the types differ.

- Open when `Wrapping` code must compute the absolute value of `self`, wrapping around at the boundary of the type. [`Wrapping` signed integers: `abs`](abs.md).
- Open when code needs the number of set or clear bits. [`Wrapping` integers: counting bits with `count_ones` and `count_zeros`](count-ones-and-count-zeros.md).
- Open when the number was read in a fixed byte order. [`Wrapping` integers: from big or little endian to the target's order with `from_be` and `from_le`](from-be-and-from-le.md).
- Open when an example of `from_be` or `from_le` with values of `i8`, `i16` or `i32` is needed. [`Wrapping` integers: examples of `from_be` and `from_le` for `i8`, `i16` and `i32`](from-be-and-from-le-examples-i8-to-i32.md).
- Open when an example of `from_le` or `from_be` with values of `i32`, `i128` or `isize` is needed. [`Wrapping` integers: examples of `from_le` and `from_be` for `i32`, `i128` and `isize`](from-be-and-from-le-examples-i32-to-isize.md).
- Open when an example of `from_be` or `from_le` with values of `u8`, `u16` or `u32` is needed. [`Wrapping` integers: examples of `from_be` and `from_le` for `u8`, `u16` and `u32`](from-be-and-from-le-examples-u8-to-u32.md).
- Open when an example of `from_le` or `from_be` with values of `u32`, `u64` or `u128` is needed. [`Wrapping` integers: examples of `from_le` and `from_be` for `u32`, `u64` and `u128`](from-be-and-from-le-examples-u32-to-u128.md).
- Open when an example of `from_be` or `from_le` with values of `usize` is needed. [`Wrapping` integers: examples of `from_be` and `from_le` for `usize`](from-be-and-from-le-examples-usize.md).
- Open when measuring how many zero bits start at the most or least significant end. [`Wrapping` integers: runs of zero bits with `leading_zeros` and `trailing_zeros`](leading-zeros-and-trailing-zeros.md).
- Open when code needs the smallest or largest value of the wrapper type, or its width. [`Wrapping` integers: range and size with `MIN`, `MAX` and `BITS`](min-max-and-bits.md).
- Open when `Wrapping` code must raise self to the power of `exp`, using exponentiation by squaring. [`Wrapping` integers: `pow`](pow.md).
- Open when `Wrapping` code must reverse the bit pattern of the integer. [`Wrapping` integers: `reverse_bits`](reverse-bits.md).
- Open when bits shifted out at one end must come back in at the other. [`Wrapping` integers: rotation with `rotate_left` and `rotate_right`](rotate-left-and-rotate-right.md).
- Open when an example of `rotate_left` or `rotate_right` with values of `i8`, `i16`, `i32`, `i128`, `isize`, `u8`, `u16`, `u32`, `u64`, `u128` or `usize` is needed. [`Wrapping` integers: examples of `rotate_left` and `rotate_right` for `i8`, `i16`, `i32`, `i128`, `isize`, `u8`, `u16`, `u32`, `u64`, `u128` and `usize`](rotate-left-and-rotate-right-examples.md).
- Open when code branches on whether the value is below, at or above zero, or needs `-1`, `0` or `1`. [`Wrapping` signed integers: testing the sign with `signum`, `is_positive` and `is_negative`](signum-is-positive-and-is-negative.md).
- Open when `Wrapping` code must reverse the byte order of the integer. [`Wrapping` integers: `swap_bytes`](swap-bytes.md).
- Open when the number must be stored in a fixed byte order. [`Wrapping` integers: from the target's order to big or little endian with `to_be` and `to_le`](to-be-and-to-le.md).
- Open when an example of `to_be` or `to_le` with values of `i8`, `i16` or `i32` is needed. [`Wrapping` integers: examples of `to_be` and `to_le` for `i8`, `i16` and `i32`](to-be-and-to-le-examples-i8-to-i32.md).
- Open when an example of `to_le` or `to_be` with values of `i32`, `i128` or `isize` is needed. [`Wrapping` integers: examples of `to_le` and `to_be` for `i32`, `i128` and `isize`](to-be-and-to-le-examples-i32-to-isize.md).
- Open when an example of `to_be` or `to_le` with values of `u8`, `u16` or `u32` is needed. [`Wrapping` integers: examples of `to_be` and `to_le` for `u8`, `u16` and `u32`](to-be-and-to-le-examples-u8-to-u32.md).
- Open when an example of `to_le` or `to_be` with values of `u32`, `u64` or `u128` is needed. [`Wrapping` integers: examples of `to_le` and `to_be` for `u32`, `u64` and `u128`](to-be-and-to-le-examples-u32-to-u128.md).
- Open when an example of `to_be` or `to_le` with values of `usize` is needed. [`Wrapping` integers: examples of `to_be` and `to_le` for `usize`](to-be-and-to-le-examples-usize.md).
- Open when `Wrapping` code must return `true` if and only if `self == 2^k` for some `k`. [`Wrapping` unsigned integers: `is_power_of_two`](is-power-of-two.md).
- Open when `Wrapping` code must return the smallest power of two greater than or equal to `self`. [`Wrapping` unsigned integers: `next_power_of_two`](next-power-of-two.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
