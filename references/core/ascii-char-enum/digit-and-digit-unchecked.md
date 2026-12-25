# `Char`: `digit` and `digit_unchecked`

## `digit`

```rust
pub const fn digit(d: u8) -> Option<Self>
```

`impl AsciiChar`. Nightly-only: `ascii_char`.

When passed the *number* `0`, `1`, …, `9`, returns the *character*
`'0'`, `'1'`, …, `'9'` respectively.

If `d >= 10`, returns `None`.

## `digit_unchecked`

```rust
pub const unsafe fn digit_unchecked(d: u8) -> Self
```

`impl AsciiChar`. Nightly-only: `ascii_char`.

When passed the *number* `0`, `1`, …, `9`, returns the *character*
`'0'`, `'1'`, …, `'9'` respectively, without checking that it's in-range.

### Safety

This is immediate UB if called with `d > 64`.

If `d >= 10` and `d <= 64`, this is allowed to return any value or panic.
Notably, it should not be expected to return hex digits, or any other
reasonable extension of the decimal digits.

(This loose safety condition is intended to simplify soundness proofs
when writing code using this method, since the implementation doesn't
need something really specific, not to make those other arguments do
something useful. It might be tightened before stabilization.)

Source: [`ascii_char.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ascii/ascii_char.rs#L494).
