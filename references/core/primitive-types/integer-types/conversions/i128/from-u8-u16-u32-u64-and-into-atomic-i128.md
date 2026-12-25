# `i128`: lossless `From` conversions from the unsigned types `u8` through `u64` and into `AtomicI128`

## `From<u8>` for `i128`

```rust
impl From<u8> for i128 {
    fn from(small: u8) -> Self;
}
```

Stable since 1.26.0; const is nightly-only: `const_convert`.

Converts from [`u8`](../../unsigned-types.md) to [`i128`](../../c-abi-compatibility.md) losslessly.

## `From<u16>` for `i128`

```rust
impl From<u16> for i128 {
    fn from(small: u16) -> Self;
}
```

Stable since 1.26.0; const is nightly-only: `const_convert`.

Converts from [`u16`](../../unsigned-types.md) to [`i128`](../../c-abi-compatibility.md) losslessly.

## `From<u32>` for `i128`

```rust
impl From<u32> for i128 {
    fn from(small: u32) -> Self;
}
```

Stable since 1.26.0; const is nightly-only: `const_convert`.

Converts from [`u32`](../../unsigned-types.md) to [`i128`](../../c-abi-compatibility.md) losslessly.

## `From<u64>` for `i128`

```rust
impl From<u64> for i128 {
    fn from(small: u64) -> Self;
}
```

Stable since 1.26.0; const is nightly-only: `const_convert`.

Converts from [`u64`](../../unsigned-types.md) to [`i128`](../../c-abi-compatibility.md) losslessly.

## `From<i128>` for `AtomicI128`

```rust
impl From<i128> for AtomicI128 {
    fn from(v: i128) -> Self;
}
```

Nightly-only: `integer_atomics`; const is nightly-only: `const_convert`.

Converts an `i128` into an `AtomicI128`.

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L190), [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs).
