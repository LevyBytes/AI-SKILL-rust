# Float types: `EXPONENT_MASK`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `EXPONENT_MASK`

For `f16`:

```rust
pub const EXPONENT_MASK: u16 = 0x7c00
```

For `f32`:

```rust
pub const EXPONENT_MASK: u32 = 0x7f80_0000
```

For `f64`:

```rust
pub const EXPONENT_MASK: u64 = 0x7ff0_0000_0000_0000
```

For `f128`:

```rust
pub const EXPONENT_MASK: u128 = 0x7fff_0000_0000_0000_0000_0000_0000_0000
```

For all these types:

`impl f64`. Nightly-only: `float_masks`.

The mask of the bits used to encode the exponent of an [`f64`](../INDEX.md).

For `f16`:

Note that the exponent is stored as a biased value, with a bias of 15 for `f16`.

For `f32`:

Note that the exponent is stored as a biased value, with a bias of 127 for `f32`.

For `f64`:

Note that the exponent is stored as a biased value, with a bias of 1024 for `f64`.

For `f128`:

Note that the exponent is stored as a biased value, with a bias of 16383 for `f128`.

For `f64`:

```rust
#![feature(float_masks)]
fn get_exp(a: f64) -> i64 {
    let bias = 1023;
    let biased = a.to_bits() & f64::EXPONENT_MASK;
    (biased >> (f64::MANTISSA_DIGITS - 1)).cast_signed() - bias
}

assert_eq!(get_exp(0.5), -1);
assert_eq!(get_exp(1.0), 0);
assert_eq!(get_exp(2.0), 1);
assert_eq!(get_exp(4.0), 2);
```

Examples for [`f16`, `f32` and `f128`](exponent-mask-examples.md).

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L361), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L603), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L602), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L367).
