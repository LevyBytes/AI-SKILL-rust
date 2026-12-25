# `f16`: lossless `From` conversions from `i8`, `u8` and `bool`, and from `f16` to `f32`, `f64` and `f128`

## `From<i8>` for `f16`

```rust
impl From<i8> for f16 {
    fn from(small: i8) -> Self;
}
```

Nightly-only: `f16`; const is nightly-only: `const_convert`.

Converts from [`i8`](../../integer-types/signed-types.md) to [`f16`](../f16-type.md) losslessly.

## `From<u8>` for `f16`

```rust
impl From<u8> for f16 {
    fn from(small: u8) -> Self;
}
```

Nightly-only: `f16`; const is nightly-only: `const_convert`.

Converts from [`u8`](../../integer-types/unsigned-types.md) to [`f16`](../f16-type.md) losslessly.

## `From<f16>` for `f32`

```rust
impl From<f16> for f32 {
    fn from(small: f16) -> Self;
}
```

Nightly-only: `f32_from_f16`; const is nightly-only: `const_convert`.

Converts from [`f16`](../f16-type.md) to [`f32`](../f32-type.md) losslessly.

## `From<f16>` for `f64`

```rust
impl From<f16> for f64 {
    fn from(small: f16) -> Self;
}
```

Nightly-only: `f16`; const is nightly-only: `const_convert`.

Converts from [`f16`](../f16-type.md) to [`f64`](../f64-type.md) losslessly.

## `From<f16>` for `f128`

```rust
impl From<f16> for f128 {
    fn from(small: f16) -> Self;
}
```

Nightly-only: `f128`; const is nightly-only: `const_convert`.

Converts from [`f16`](../f16-type.md) to [`f128`](../f128-type.md) losslessly.

## `From<bool>` for `f16`

```rust
impl From<bool> for f16 {
    fn from(small: bool) -> Self;
}
```

Nightly-only: `f16`; const is nightly-only: `const_convert`.

Converts a [`bool`](../../bool-type/bool-type.md) to [`f16`](../f16-type.md) losslessly.
The resulting value is positive `0.0` for `false` and `1.0` for `true` values.

### Examples

```rust
# #![allow(unused_features)]
#![feature(f16)]
# #[cfg(all(target_arch = "x86_64", target_os = "linux"))] {

let x = f16::from(false);
assert_eq!(x, 0.0);
assert!(x.is_sign_positive());

let y = f16::from(true);
assert_eq!(y, 1.0);
# }
```

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L223).
