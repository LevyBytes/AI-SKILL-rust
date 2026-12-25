# `f32`: `From<bool>`, and `From<f32>` for `f64` and `f128`

## `From<f32>` for `f64`

```rust
impl From<f32> for f64 {
    fn from(small: f32) -> Self;
}
```

Stable since 1.6.0; const is nightly-only: `const_convert`.

Converts from [`f32`](../f32-type.md) to [`f64`](../f64-type.md) losslessly.

## `From<f32>` for `f128`

```rust
impl From<f32> for f128 {
    fn from(small: f32) -> Self;
}
```

Nightly-only: `f128`; const is nightly-only: `const_convert`.

Converts from [`f32`](../f32-type.md) to [`f128`](../f128-type.md) losslessly.

## `From<bool>` for `f32`

```rust
impl From<bool> for f32 {
    fn from(small: bool) -> Self;
}
```

Stable since 1.68.0; const is nightly-only: `const_convert`.

Converts a [`bool`](../../bool-type/bool-type.md) to [`f32`](../f32-type.md) losslessly.
The resulting value is positive `0.0` for `false` and `1.0` for `true` values.

### Examples

```rust
let x = f32::from(false);
assert_eq!(x, 0.0);
assert!(x.is_sign_positive());

let y = f32::from(true);
assert_eq!(y, 1.0);
```

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L258).
