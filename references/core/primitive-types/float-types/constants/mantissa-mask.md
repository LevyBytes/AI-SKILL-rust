# Float types: `MANTISSA_MASK`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `MANTISSA_MASK`

For `f16`:

```rust
pub const MANTISSA_MASK: u16 = 0x03ff
```

For `f32`:

```rust
pub const MANTISSA_MASK: u32 = 0x007f_ffff
```

For `f64`:

```rust
pub const MANTISSA_MASK: u64 = 0x000f_ffff_ffff_ffff
```

For `f128`:

```rust
pub const MANTISSA_MASK: u128 = 0x0000_ffff_ffff_ffff_ffff_ffff_ffff_ffff
```

For all these types:

`impl f64`. Nightly-only: `float_masks`.

The mask of the bits used to encode the mantissa of an [`f64`](../INDEX.md).

For `f16` and `f128`:

```rust
#![feature(float_masks)]
#![feature(f16)]
# #[cfg(target_has_reliable_f16)] {
let mantissa_mask = f16::MANTISSA_MASK;

assert_eq!(0f16.to_bits() & mantissa_mask, 0x0);
assert_eq!(1f16.to_bits() & mantissa_mask, 0x0);

// multiplying a finite value by a power of 2 doesn't change its mantissa
// unless the result or initial value is not normal.
let a = 1.6552f16;
let b = 4.0 * a;
assert_eq!(a.to_bits() & mantissa_mask, b.to_bits() & mantissa_mask);

// The maximum and minimum values have a saturated significand
assert_eq!(f16::MAX.to_bits() & f16::MANTISSA_MASK, f16::MANTISSA_MASK);
assert_eq!(f16::MIN.to_bits() & f16::MANTISSA_MASK, f16::MANTISSA_MASK);
# }
```

For `f32` and `f64`:

```rust
#![feature(float_masks)]
let mantissa_mask = f64::MANTISSA_MASK;

assert_eq!(0f64.to_bits() & mantissa_mask, 0x0);
assert_eq!(1f64.to_bits() & mantissa_mask, 0x0);

// multiplying a finite value by a power of 2 doesn't change its mantissa
// unless the result or initial value is not normal.
let a = 1.6552f64;
let b = 4.0 * a;
assert_eq!(a.to_bits() & mantissa_mask, b.to_bits() & mantissa_mask);

// The maximum and minimum values have a saturated significand
assert_eq!(f64::MAX.to_bits() & f64::MANTISSA_MASK, f64::MANTISSA_MASK);
assert_eq!(f64::MIN.to_bits() & f64::MANTISSA_MASK, f64::MANTISSA_MASK);
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L361), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L603), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L602), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L367).
