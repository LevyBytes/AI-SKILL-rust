# `i64`: lossless `From` conversions from the unsigned types `u8` through `u32` and into `f128` and `AtomicI64`

## `From<u8>` for `i64`

```rust
impl From<u8> for i64 {
    fn from(small: u8) -> Self;
}
```

Stable since 1.5.0; const is nightly-only: `const_convert`.

Converts from [`u8`](../../unsigned-types.md) to [`i64`](../../signed-types.md) losslessly.

## `From<u16>` for `i64`

```rust
impl From<u16> for i64 {
    fn from(small: u16) -> Self;
}
```

Stable since 1.5.0; const is nightly-only: `const_convert`.

Converts from [`u16`](../../unsigned-types.md) to [`i64`](../../signed-types.md) losslessly.

## `From<u32>` for `i64`

```rust
impl From<u32> for i64 {
    fn from(small: u32) -> Self;
}
```

Stable since 1.5.0; const is nightly-only: `const_convert`.

Converts from [`u32`](../../unsigned-types.md) to [`i64`](../../signed-types.md) losslessly.

## `From<i64>` for `f128`

```rust
impl From<i64> for f128 {
    fn from(small: i64) -> Self;
}
```

Nightly-only: `f128`; const is nightly-only: `const_convert`.

Converts from [`i64`](../../signed-types.md) to [`f128`](../../../float-types/f128-type.md) losslessly.

## `From<i64>` for `AtomicI64`

```rust
impl From<i64> for AtomicI64 {
    fn from(v: i64) -> Self;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Converts an `i64` into an `AtomicI64`.

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L189), [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs).
