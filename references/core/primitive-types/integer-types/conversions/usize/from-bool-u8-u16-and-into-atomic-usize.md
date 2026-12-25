# `usize`: lossless `From` conversions from `bool`, `u8` and `u16` and into `AtomicUsize`

## `From<bool>` for `usize`

```rust
impl From<bool> for usize {
    fn from(b: bool) -> Self;
}
```

Stable since 1.28.0; const is nightly-only: `const_convert`.

Converts from [`bool`](../../../bool-type/bool-type.md) to
[`usize`](../../unsigned-types.md)
, by turning `false` into `0` and `true` into `1`.

### Examples

```rust
assert_eq!(usize::from(false), 0);

assert_eq!(usize::from(true), 1);
```

## `From<u8>` for `usize`

```rust
impl From<u8> for usize {
    fn from(small: u8) -> Self;
}
```

Stable since 1.5.0; const is nightly-only: `const_convert`.

Converts from [`u8`](../../unsigned-types.md) to [`usize`](../../unsigned-types.md) losslessly.

## `From<u16>` for `usize`

```rust
impl From<u16> for usize {
    fn from(small: u16) -> Self;
}
```

Stable since 1.26.0; const is nightly-only: `const_convert`.

Converts from [`u16`](../../unsigned-types.md) to [`usize`](../../unsigned-types.md) losslessly.

## `From<usize>` for `AtomicUsize`

```rust
impl From<usize> for AtomicUsize {
    fn from(v: usize) -> Self;
}
```

Stable since 1.23.0; const is nightly-only: `const_convert`.

Converts an `usize` into an `AtomicUsize`.

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L140), [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs).
