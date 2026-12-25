# Float types: `to_int_strict`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `to_int_strict`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub fn to_int_strict<Int>(self) -> Int
where
    Self: FloatToInt<Int>,
```

`impl f64`. Nightly-only: `float_conversions`.

Rounds toward zero and converts to any primitive integer type.

This is equivalent to `self.to_int_checked().unwrap()`.

### Panics

Panics if the value is `NaN`, infinite, or does not fit in the target type.

For `f16` and `f128`:

```rust
#![feature(float_conversions, f16)]
# #[cfg(target_has_reliable_f16)] {

assert_eq!(4.6_f16.to_int_strict::<u8>(), 4);
# }
```

For `f32` and `f64`:

```rust
#![feature(float_conversions)]

assert_eq!(255.5_f64.to_int_strict::<u8>(), 255);
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L1067), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L1264), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L1245), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L1071).
