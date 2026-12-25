# Float types: `to_int_saturating` and `to_int_checked`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `to_int_saturating`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub fn to_int_saturating<Int>(self) -> Int
where
    Self: FloatToInt<Int>,
```

`impl f64`. Nightly-only: `float_conversions`.

Rounds toward zero and converts to any primitive integer type, saturating
at the type's boundaries and mapping `NaN` to zero.

This is equivalent to `self as Int`.

For `f16` and `f128`:

```rust
#![feature(float_conversions, f16)]
# #[cfg(target_has_reliable_f16)] {

assert_eq!(4.6_f16.to_int_saturating::<u8>(), 4);
assert_eq!(f16::NAN.to_int_saturating::<u8>(), 0);
# }
```

For `f32` and `f64`:

```rust
#![feature(float_conversions)]

assert_eq!(255.5_f64.to_int_saturating::<u8>(), 255);
assert_eq!(300.0_f64.to_int_saturating::<u8>(), 255);
assert_eq!((-1.0_f64).to_int_saturating::<u8>(), 0);
assert_eq!(f64::NAN.to_int_saturating::<u8>(), 0);
```

## `to_int_checked`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub fn to_int_checked<Int>(self) -> Option<Int>
where
    Self: FloatToInt<Int>,
```

`impl f64`. Nightly-only: `float_conversions`.

Rounds toward zero and converts to any primitive integer type, returning
`None` if the value is `NaN`, infinite, or does not fit in the target type.

For `f16` and `f128`:

```rust
#![feature(float_conversions, f16)]
# #[cfg(target_has_reliable_f16)] {

assert_eq!(4.6_f16.to_int_checked::<u8>(), Some(4));
assert_eq!(f16::NAN.to_int_checked::<u8>(), None);
# }
```

For `f32` and `f64`:

```rust
#![feature(float_conversions)]

assert_eq!(255.5_f64.to_int_checked::<u8>(), Some(255));
assert_eq!(256.0_f64.to_int_checked::<u8>(), None);
assert_eq!(f64::NAN.to_int_checked::<u8>(), None);
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L1067), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L1264), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L1245), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L1071).
