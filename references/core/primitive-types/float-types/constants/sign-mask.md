# Float types: `SIGN_MASK`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `SIGN_MASK`

For `f16`:

```rust
pub const SIGN_MASK: u16 = 0x8000
```

For `f32`:

```rust
pub const SIGN_MASK: u32 = 0x8000_0000
```

For `f64`:

```rust
pub const SIGN_MASK: u64 = 0x8000_0000_0000_0000
```

For `f128`:

```rust
pub const SIGN_MASK: u128 = 0x8000_0000_0000_0000_0000_0000_0000_0000
```

For all these types:

`impl f64`. Nightly-only: `float_masks`.

The mask of the bit used to encode the sign of an [`f64`](../INDEX.md).

This bit is set when the sign is negative and unset when the sign is
positive.
If you only need to check whether a value is positive or negative,
[`is_sign_positive`](../is-sign-positive-and-is-sign-negative.md#is_sign_positive) or [`is_sign_negative`](../is-sign-positive-and-is-sign-negative.md#is_sign_negative) can be used.

For `f16` and `f128`:

```rust
#![feature(float_masks)]
#![feature(f16)]
# #[cfg(target_has_reliable_f16)] {
let sign_mask = f16::SIGN_MASK;
let a = 1.6552f16;
let a_bits = a.to_bits();

assert_eq!(a_bits & sign_mask, 0x0);
assert_eq!(f16::from_bits(a_bits ^ sign_mask), -a);
assert_eq!(sign_mask, (-0.0f16).to_bits());
# }
```

For `f32` and `f64`:

```rust
#![feature(float_masks)]
let sign_mask = f64::SIGN_MASK;
let a = 1.6552f64;
let a_bits = a.to_bits();

assert_eq!(a_bits & sign_mask, 0x0);
assert_eq!(f64::from_bits(a_bits ^ sign_mask), -a);
assert_eq!(sign_mask, (-0.0f64).to_bits());
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L361), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L603), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L602), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L367).
