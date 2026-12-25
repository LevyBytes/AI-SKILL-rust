# Division by `NonZero`

- Open when the quotient of `u8`, `u16` or `u32` should need no check for zero and never panic, because the divisor's type rules zero out. [`/` with a `NonZero` divisor: `Div` for `u8`, `u16` and `u32`](div-for-u8-u16-and-u32.md).
- Open when the quotient of `u64`, `u128` or `usize` should need no check for zero and never panic, because the divisor's type rules zero out. [`/` with a `NonZero` divisor: `Div` for `u64`, `u128` and `usize`](div-for-u64-u128-and-usize.md).
- Open when `u8`, `u16` or `u32` is divided in place by a value whose type rules out zero, so it needs no check and cannot panic. [`/=` with a `NonZero` divisor: `DivAssign` for `u8`, `u16` and `u32`](div-assign-for-u8-u16-and-u32.md).
- Open when `u64`, `u128` or `usize` is divided in place by a value whose type rules out zero, so it needs no check and cannot panic. [`/=` with a `NonZero` divisor: `DivAssign` for `u64`, `u128` and `usize`](div-assign-for-u64-u128-and-usize.md).
- Open when code takes the remainder of `u8`, `u16`, `u32`, `u64`, `u128` or `usize` by a value whose type rules out zero, so it needs no check and cannot panic. [`%` with a `NonZero` divisor: `Rem` for `u8`, `u16`, `u32`, `u64`, `u128` and `usize`](rem-for-all-unsigned-types.md).
- Open when `u8`, `u16`, `u32`, `u64`, `u128` or `usize` is replaced by its own remainder after division by a value whose type rules out zero, so it needs no check and cannot panic. [`%=` with a `NonZero` divisor: `RemAssign` for `u8`, `u16`, `u32`, `u64`, `u128` and `usize`](rem-assign-for-all-unsigned-types.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
