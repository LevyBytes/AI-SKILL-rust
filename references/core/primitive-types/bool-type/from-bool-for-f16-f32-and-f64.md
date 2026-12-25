# `bool`: `From<bool>` for `f16`, `f32` and `f64`

## `From<bool>` for `f16`

```rust
impl From<bool> for f16 {
    fn from(small: bool) -> Self;
}
```

Nightly-only: `f16`; const is nightly-only: `const_convert`.

Converts a [`bool`](bool-type.md) to [`f16`](../float-types/f16-type.md) losslessly.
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

## `From<bool>` for `f32`

```rust
impl From<bool> for f32 {
    fn from(small: bool) -> Self;
}
```

Stable since 1.68.0; const is nightly-only: `const_convert`.

Converts a [`bool`](bool-type.md) to [`f32`](../float-types/f32-type.md) losslessly.
The resulting value is positive `0.0` for `false` and `1.0` for `true` values.

### Examples

```rust
let x = f32::from(false);
assert_eq!(x, 0.0);
assert!(x.is_sign_positive());

let y = f32::from(true);
assert_eq!(y, 1.0);
```

## `From<bool>` for `f64`

```rust
impl From<bool> for f64 {
    fn from(small: bool) -> Self;
}
```

Stable since 1.68.0; const is nightly-only: `const_convert`.

Converts a [`bool`](bool-type.md) to [`f64`](../float-types/f64-type.md) losslessly.
The resulting value is positive `0.0` for `false` and `1.0` for `true` values.

### Examples

```rust
let x = f64::from(false);
assert_eq!(x, 0.0);
assert!(x.is_sign_positive());

let y = f64::from(true);
assert_eq!(y, 1.0);
```

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L296).
