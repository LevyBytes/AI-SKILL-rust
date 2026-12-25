# Float types: `cast` to another float type

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub fn cast<Flt>(self) -> Flt
where
    Self: FloatToFloat<Flt>,
```

`impl f64`. Nightly-only: `float_conversions`.

Converts to the target float type, rounding as defined in IEEE 754.

This is equivalent to `self as Flt`. Narrowing to a smaller type can
produce an infinity.

For `f64`:

```rust
#![feature(float_conversions)]

let x = 1.5_f64;
assert_eq!(x.cast::<f32>(), 1.5_f32);
```

Examples for [`f16`, `f32` and `f128`](cast-examples.md).

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L1044), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L1240), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L1222), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L1048).
