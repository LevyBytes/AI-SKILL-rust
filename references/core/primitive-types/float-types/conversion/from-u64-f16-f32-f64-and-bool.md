# `f128`: lossless `From` conversions from `u64`, `f16`, `f32`, `f64` and `bool`

## `From<u64>` for `f128`

```rust
impl From<u64> for f128 {
    fn from(small: u64) -> Self;
}
```

Nightly-only: `f128`; const is nightly-only: `const_convert`.

Converts from [`u64`](../../integer-types/unsigned-types.md) to [`f128`](../f128-type.md) losslessly.

## `From<f16>` for `f128`

```rust
impl From<f16> for f128 {
    fn from(small: f16) -> Self;
}
```

Nightly-only: `f128`; const is nightly-only: `const_convert`.

Converts from [`f16`](../f16-type.md) to [`f128`](../f128-type.md) losslessly.

## `From<f32>` for `f128`

```rust
impl From<f32> for f128 {
    fn from(small: f32) -> Self;
}
```

Nightly-only: `f128`; const is nightly-only: `const_convert`.

Converts from [`f32`](../f32-type.md) to [`f128`](../f128-type.md) losslessly.

## `From<f64>` for `f128`

```rust
impl From<f64> for f128 {
    fn from(small: f64) -> Self;
}
```

Nightly-only: `f128`; const is nightly-only: `const_convert`.

Converts from [`f64`](../f64-type.md) to [`f128`](../f128-type.md) losslessly.

## `From<bool>` for `f128`

```rust
impl From<bool> for f128 {
    fn from(small: bool) -> Self;
}
```

Nightly-only: `f128`; const is nightly-only: `const_convert`.

Converts a [`bool`](../../bool-type/bool-type.md) to [`f128`](../f128-type.md) losslessly.
The resulting value is positive `0.0` for `false` and `1.0` for `true` values.

### Examples

```rust
# #![allow(unused_features)]
#![feature(f128)]
# #[cfg(all(target_arch = "x86_64", target_os = "linux"))] {

let x = f128::from(false);
assert_eq!(x, 0.0);
assert!(x.is_sign_positive());

let y = f128::from(true);
assert_eq!(y, 1.0);
# }
```

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L244).
