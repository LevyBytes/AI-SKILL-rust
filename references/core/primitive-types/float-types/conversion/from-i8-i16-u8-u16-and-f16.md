# `f32`: lossless `From` conversions from `i8`, `i16`, `u8`, `u16` and `f16`

## `From<i8>` for `f32`

```rust
impl From<i8> for f32 {
    fn from(small: i8) -> Self;
}
```

Stable since 1.6.0; const is nightly-only: `const_convert`.

Converts from [`i8`](../../integer-types/signed-types.md) to [`f32`](../f32-type.md) losslessly.

## `From<i16>` for `f32`

```rust
impl From<i16> for f32 {
    fn from(small: i16) -> Self;
}
```

Stable since 1.6.0; const is nightly-only: `const_convert`.

Converts from [`i16`](../../integer-types/signed-types.md) to [`f32`](../f32-type.md) losslessly.

## `From<u8>` for `f32`

```rust
impl From<u8> for f32 {
    fn from(small: u8) -> Self;
}
```

Stable since 1.6.0; const is nightly-only: `const_convert`.

Converts from [`u8`](../../integer-types/unsigned-types.md) to [`f32`](../f32-type.md) losslessly.

## `From<u16>` for `f32`

```rust
impl From<u16> for f32 {
    fn from(small: u16) -> Self;
}
```

Stable since 1.6.0; const is nightly-only: `const_convert`.

Converts from [`u16`](../../integer-types/unsigned-types.md) to [`f32`](../f32-type.md) losslessly.

## `From<f16>` for `f32`

```rust
impl From<f16> for f32 {
    fn from(small: f16) -> Self;
}
```

Nightly-only: `f32_from_f16`; const is nightly-only: `const_convert`.

Converts from [`f16`](../f16-type.md) to [`f32`](../f32-type.md) losslessly.

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L224).
