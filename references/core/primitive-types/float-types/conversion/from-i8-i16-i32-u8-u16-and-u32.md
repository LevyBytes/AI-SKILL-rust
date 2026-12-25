# `f64`: lossless `From` conversions from the signed types `i8` through `i32` and the unsigned types `u8` through `u32`

## `From<i8>` for `f64`

```rust
impl From<i8> for f64 {
    fn from(small: i8) -> Self;
}
```

Stable since 1.6.0; const is nightly-only: `const_convert`.

Converts from [`i8`](../../integer-types/signed-types.md) to [`f64`](../f64-type.md) losslessly.

## `From<i16>` for `f64`

```rust
impl From<i16> for f64 {
    fn from(small: i16) -> Self;
}
```

Stable since 1.6.0; const is nightly-only: `const_convert`.

Converts from [`i16`](../../integer-types/signed-types.md) to [`f64`](../f64-type.md) losslessly.

## `From<i32>` for `f64`

```rust
impl From<i32> for f64 {
    fn from(small: i32) -> Self;
}
```

Stable since 1.6.0; const is nightly-only: `const_convert`.

Converts from [`i32`](../../integer-types/signed-types.md) to [`f64`](../f64-type.md) losslessly.

## `From<u8>` for `f64`

```rust
impl From<u8> for f64 {
    fn from(small: u8) -> Self;
}
```

Stable since 1.6.0; const is nightly-only: `const_convert`.

Converts from [`u8`](../../integer-types/unsigned-types.md) to [`f64`](../f64-type.md) losslessly.

## `From<u16>` for `f64`

```rust
impl From<u16> for f64 {
    fn from(small: u16) -> Self;
}
```

Stable since 1.6.0; const is nightly-only: `const_convert`.

Converts from [`u16`](../../integer-types/unsigned-types.md) to [`f64`](../f64-type.md) losslessly.

## `From<u32>` for `f64`

```rust
impl From<u32> for f64 {
    fn from(small: u32) -> Self;
}
```

Stable since 1.6.0; const is nightly-only: `const_convert`.

Converts from [`u32`](../../integer-types/unsigned-types.md) to [`f64`](../f64-type.md) losslessly.

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L225).
