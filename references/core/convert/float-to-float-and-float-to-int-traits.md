# `std::convert::FloatToFloat` and `FloatToInt` traits

## `FloatToFloat` trait

```rust
pub trait FloatToFloat<Flt>: Sized
```

`std::convert::FloatToFloat`, also `core::convert::FloatToFloat`. Nightly-only: `float_conversions`.

Supporting trait for the inherent `cast` method converting between float types.
Typically doesn’t need to be used directly.

## `FloatToInt` trait

```rust
pub trait FloatToInt<Int>: Sized
```

`std::convert::FloatToInt`, also `core::convert::FloatToInt`. Nightly-only: `convert_float_to_int`.

Supporting trait for inherent methods of `f32` and `f64` such as `to_int_unchecked`.
Typically doesn’t need to be used directly.

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L89).
