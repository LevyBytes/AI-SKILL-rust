# `i8`: lossless `From` conversions into `isize`, `f16`, `f32`, `f64`, `f128` and `AtomicI8`

## `From<i8>` for `isize`

```rust
impl From<i8> for isize {
    fn from(small: i8) -> Self;
}
```

Stable since 1.5.0; const is nightly-only: `const_convert`.

Converts from [`i8`](../../signed-types.md) to [`isize`](../../signed-types.md) losslessly.

## `From<i8>` for `f16`

```rust
impl From<i8> for f16 {
    fn from(small: i8) -> Self;
}
```

Nightly-only: `f16`; const is nightly-only: `const_convert`.

Converts from [`i8`](../../signed-types.md) to [`f16`](../../../float-types/f16-type.md) losslessly.

## `From<i8>` for `f32`

```rust
impl From<i8> for f32 {
    fn from(small: i8) -> Self;
}
```

Stable since 1.6.0; const is nightly-only: `const_convert`.

Converts from [`i8`](../../signed-types.md) to [`f32`](../../../float-types/f32-type.md) losslessly.

## `From<i8>` for `f64`

```rust
impl From<i8> for f64 {
    fn from(small: i8) -> Self;
}
```

Stable since 1.6.0; const is nightly-only: `const_convert`.

Converts from [`i8`](../../signed-types.md) to [`f64`](../../../float-types/f64-type.md) losslessly.

## `From<i8>` for `f128`

```rust
impl From<i8> for f128 {
    fn from(small: i8) -> Self;
}
```

Nightly-only: `f128`; const is nightly-only: `const_convert`.

Converts from [`i8`](../../signed-types.md) to [`f128`](../../../float-types/f128-type.md) losslessly.

## `From<i8>` for `AtomicI8`

```rust
impl From<i8> for AtomicI8 {
    fn from(v: i8) -> Self;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Converts an `i8` into an `AtomicI8`.

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L178), [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs).
