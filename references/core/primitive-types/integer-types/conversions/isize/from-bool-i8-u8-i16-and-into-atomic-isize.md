# `isize`: lossless `From` conversions from `bool`, `i8`, `u8` and `i16` and into `AtomicIsize`

## `From<bool>` for `isize`

```rust
impl From<bool> for isize {
    fn from(b: bool) -> Self;
}
```

Stable since 1.28.0; const is nightly-only: `const_convert`.

Converts from [`bool`](../../../bool-type/bool-type.md) to
[`isize`](../../signed-types.md)
, by turning `false` into `0` and `true` into `1`.

### Examples

```rust
assert_eq!(isize::from(false), 0);

assert_eq!(isize::from(true), 1);
```

## `From<i8>` for `isize`

```rust
impl From<i8> for isize {
    fn from(small: i8) -> Self;
}
```

Stable since 1.5.0; const is nightly-only: `const_convert`.

Converts from [`i8`](../../signed-types.md) to [`isize`](../../signed-types.md) losslessly.

## `From<u8>` for `isize`

```rust
impl From<u8> for isize {
    fn from(small: u8) -> Self;
}
```

Stable since 1.26.0; const is nightly-only: `const_convert`.

Converts from [`u8`](../../unsigned-types.md) to [`isize`](../../signed-types.md) losslessly.

## `From<i16>` for `isize`

```rust
impl From<i16> for isize {
    fn from(small: i16) -> Self;
}
```

Stable since 1.26.0; const is nightly-only: `const_convert`.

Converts from [`i16`](../../signed-types.md) to [`isize`](../../signed-types.md) losslessly.

## `From<isize>` for `AtomicIsize`

```rust
impl From<isize> for AtomicIsize {
    fn from(v: isize) -> Self;
}
```

Stable since 1.23.0; const is nightly-only: `const_convert`.

Converts an `isize` into an `AtomicIsize`.

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L141), [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs).
