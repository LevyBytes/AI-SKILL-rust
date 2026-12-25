# `i32`: lossless `From` conversions from `u8` and `u16` and into `f64`, `f128` and `AtomicI32`

## `From<u8>` for `i32`

```rust
impl From<u8> for i32 {
    fn from(small: u8) -> Self;
}
```

Stable since 1.5.0; const is nightly-only: `const_convert`.

Converts from [`u8`](../../unsigned-types.md) to [`i32`](../../signed-types.md) losslessly.

## `From<u16>` for `i32`

```rust
impl From<u16> for i32 {
    fn from(small: u16) -> Self;
}
```

Stable since 1.5.0; const is nightly-only: `const_convert`.

Converts from [`u16`](../../unsigned-types.md) to [`i32`](../../signed-types.md) losslessly.

## `From<i32>` for `f64`

```rust
impl From<i32> for f64 {
    fn from(small: i32) -> Self;
}
```

Stable since 1.6.0; const is nightly-only: `const_convert`.

Converts from [`i32`](../../signed-types.md) to [`f64`](../../../float-types/f64-type.md) losslessly.

## `From<i32>` for `f128`

```rust
impl From<i32> for f128 {
    fn from(small: i32) -> Self;
}
```

Nightly-only: `f128`; const is nightly-only: `const_convert`.

Converts from [`i32`](../../signed-types.md) to [`f128`](../../../float-types/f128-type.md) losslessly.

## `From<i32>` for `AtomicI32`

```rust
impl From<i32> for AtomicI32 {
    fn from(v: i32) -> Self;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Converts an `i32` into an `AtomicI32`.

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L188), [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs).
