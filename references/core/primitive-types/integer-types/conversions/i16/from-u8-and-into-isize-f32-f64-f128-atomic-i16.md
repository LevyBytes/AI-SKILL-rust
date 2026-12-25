# `i16`: lossless `From` conversions from `u8` and into `isize`, `f32`, `f64`, `f128` and `AtomicI16`

## `From<u8>` for `i16`

```rust
impl From<u8> for i16 {
    fn from(small: u8) -> Self;
}
```

Stable since 1.5.0; const is nightly-only: `const_convert`.

Converts from [`u8`](../../unsigned-types.md) to [`i16`](../../signed-types.md) losslessly.

## `From<i16>` for `isize`

```rust
impl From<i16> for isize {
    fn from(small: i16) -> Self;
}
```

Stable since 1.26.0; const is nightly-only: `const_convert`.

Converts from [`i16`](../../signed-types.md) to [`isize`](../../signed-types.md) losslessly.

## `From<i16>` for `f32`

```rust
impl From<i16> for f32 {
    fn from(small: i16) -> Self;
}
```

Stable since 1.6.0; const is nightly-only: `const_convert`.

Converts from [`i16`](../../signed-types.md) to [`f32`](../../../float-types/f32-type.md) losslessly.

## `From<i16>` for `f64`

```rust
impl From<i16> for f64 {
    fn from(small: i16) -> Self;
}
```

Stable since 1.6.0; const is nightly-only: `const_convert`.

Converts from [`i16`](../../signed-types.md) to [`f64`](../../../float-types/f64-type.md) losslessly.

## `From<i16>` for `f128`

```rust
impl From<i16> for f128 {
    fn from(small: i16) -> Self;
}
```

Nightly-only: `f128`; const is nightly-only: `const_convert`.

Converts from [`i16`](../../signed-types.md) to [`f128`](../../../float-types/f128-type.md) losslessly.

## `From<i16>` for `AtomicI16`

```rust
impl From<i16> for AtomicI16 {
    fn from(v: i16) -> Self;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Converts an `i16` into an `AtomicI16`.

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L187), [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs).
