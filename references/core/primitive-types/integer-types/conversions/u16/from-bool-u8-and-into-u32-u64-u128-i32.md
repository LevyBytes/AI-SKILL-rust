# `u16`: lossless `From` conversions from `bool` and `u8` and into the unsigned types `u32` through `u128` and `i32`

## `From<bool>` for `u16`

```rust
impl From<bool> for u16 {
    fn from(b: bool) -> Self;
}
```

Stable since 1.28.0; const is nightly-only: `const_convert`.

Converts from [`bool`](../../../bool-type/bool-type.md) to
[`u16`](../../unsigned-types.md)
, by turning `false` into `0` and `true` into `1`.

### Examples

```rust
assert_eq!(u16::from(false), 0);

assert_eq!(u16::from(true), 1);
```

## `From<u8>` for `u16`

```rust
impl From<u8> for u16 {
    fn from(small: u8) -> Self;
}
```

Stable since 1.5.0; const is nightly-only: `const_convert`.

Converts from [`u8`](../../unsigned-types.md) to [`u16`](../../unsigned-types.md) losslessly.

## `From<u16>` for `u32`

```rust
impl From<u16> for u32 {
    fn from(small: u16) -> Self;
}
```

Stable since 1.5.0; const is nightly-only: `const_convert`.

Converts from [`u16`](../../unsigned-types.md) to [`u32`](../../unsigned-types.md) losslessly.

## `From<u16>` for `u64`

```rust
impl From<u16> for u64 {
    fn from(small: u16) -> Self;
}
```

Stable since 1.5.0; const is nightly-only: `const_convert`.

Converts from [`u16`](../../unsigned-types.md) to [`u64`](../../unsigned-types.md) losslessly.

## `From<u16>` for `u128`

```rust
impl From<u16> for u128 {
    fn from(small: u16) -> Self;
}
```

Stable since 1.26.0; const is nightly-only: `const_convert`.

Converts from [`u16`](../../unsigned-types.md) to [`u128`](../../unsigned-types.md) losslessly.

## `From<u16>` for `i32`

```rust
impl From<u16> for i32 {
    fn from(small: u16) -> Self;
}
```

Stable since 1.5.0; const is nightly-only: `const_convert`.

Converts from [`u16`](../../unsigned-types.md) to [`i32`](../../signed-types.md) losslessly.

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L140).
