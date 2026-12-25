# `u8`: lossless `From` conversions into the signed types `i16` through `i128`, `isize`, `f16` and `f32`

## `From<u8>` for `i16`

```rust
impl From<u8> for i16 {
    fn from(small: u8) -> Self;
}
```

Stable since 1.5.0; const is nightly-only: `const_convert`.

Converts from [`u8`](../../unsigned-types.md) to [`i16`](../../signed-types.md) losslessly.

## `From<u8>` for `i32`

```rust
impl From<u8> for i32 {
    fn from(small: u8) -> Self;
}
```

Stable since 1.5.0; const is nightly-only: `const_convert`.

Converts from [`u8`](../../unsigned-types.md) to [`i32`](../../signed-types.md) losslessly.

## `From<u8>` for `i64`

```rust
impl From<u8> for i64 {
    fn from(small: u8) -> Self;
}
```

Stable since 1.5.0; const is nightly-only: `const_convert`.

Converts from [`u8`](../../unsigned-types.md) to [`i64`](../../signed-types.md) losslessly.

## `From<u8>` for `i128`

```rust
impl From<u8> for i128 {
    fn from(small: u8) -> Self;
}
```

Stable since 1.26.0; const is nightly-only: `const_convert`.

Converts from [`u8`](../../unsigned-types.md) to [`i128`](../../c-abi-compatibility.md) losslessly.

## `From<u8>` for `isize`

```rust
impl From<u8> for isize {
    fn from(small: u8) -> Self;
}
```

Stable since 1.26.0; const is nightly-only: `const_convert`.

Converts from [`u8`](../../unsigned-types.md) to [`isize`](../../signed-types.md) losslessly.

## `From<u8>` for `f16`

```rust
impl From<u8> for f16 {
    fn from(small: u8) -> Self;
}
```

Nightly-only: `f16`; const is nightly-only: `const_convert`.

Converts from [`u8`](../../unsigned-types.md) to [`f16`](../../../float-types/f16-type.md) losslessly.

## `From<u8>` for `f32`

```rust
impl From<u8> for f32 {
    fn from(small: u8) -> Self;
}
```

Stable since 1.6.0; const is nightly-only: `const_convert`.

Converts from [`u8`](../../unsigned-types.md) to [`f32`](../../../float-types/f32-type.md) losslessly.

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L187).
