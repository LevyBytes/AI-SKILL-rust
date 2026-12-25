# `u16`: lossless `From` conversions into `i64`, `i128`, `usize`, `f32`, `f64`, `f128` and `AtomicU16`

## `From<u16>` for `i64`

```rust
impl From<u16> for i64 {
    fn from(small: u16) -> Self;
}
```

Stable since 1.5.0; const is nightly-only: `const_convert`.

Converts from [`u16`](../../unsigned-types.md) to [`i64`](../../signed-types.md) losslessly.

## `From<u16>` for `i128`

```rust
impl From<u16> for i128 {
    fn from(small: u16) -> Self;
}
```

Stable since 1.26.0; const is nightly-only: `const_convert`.

Converts from [`u16`](../../unsigned-types.md) to [`i128`](../../c-abi-compatibility.md) losslessly.

## `From<u16>` for `usize`

```rust
impl From<u16> for usize {
    fn from(small: u16) -> Self;
}
```

Stable since 1.26.0; const is nightly-only: `const_convert`.

Converts from [`u16`](../../unsigned-types.md) to [`usize`](../../unsigned-types.md) losslessly.

## `From<u16>` for `f32`

```rust
impl From<u16> for f32 {
    fn from(small: u16) -> Self;
}
```

Stable since 1.6.0; const is nightly-only: `const_convert`.

Converts from [`u16`](../../unsigned-types.md) to [`f32`](../../../float-types/f32-type.md) losslessly.

## `From<u16>` for `f64`

```rust
impl From<u16> for f64 {
    fn from(small: u16) -> Self;
}
```

Stable since 1.6.0; const is nightly-only: `const_convert`.

Converts from [`u16`](../../unsigned-types.md) to [`f64`](../../../float-types/f64-type.md) losslessly.

## `From<u16>` for `f128`

```rust
impl From<u16> for f128 {
    fn from(small: u16) -> Self;
}
```

Nightly-only: `f128`; const is nightly-only: `const_convert`.

Converts from [`u16`](../../unsigned-types.md) to [`f128`](../../../float-types/f128-type.md) losslessly.

## `From<u16>` for `AtomicU16`

```rust
impl From<u16> for AtomicU16 {
    fn from(v: u16) -> Self;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Converts an `u16` into an `AtomicU16`.

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L192), [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs).
