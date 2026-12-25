# `NonZero` `From` between integer types: `u8` to `u16`, `u32`, `u64`, `u128` and `usize`; `u16` to `u32` and `u64`

## `From<NonZero<u8>>` for `NonZero<u16>`

```rust
impl From<NonZero<u8>> for NonZero<u16> {
    fn from(small: NonZero<u8>) -> Self;
}
```

Stable since 1.41.0; const is nightly-only: `const_convert`.

Converts [`NonZero<u8>`](../non-zero-struct.md) 
to [`NonZero<u16>`](../non-zero-struct.md) losslessly.

## `From<NonZero<u8>>` for `NonZero<u32>`

```rust
impl From<NonZero<u8>> for NonZero<u32> {
    fn from(small: NonZero<u8>) -> Self;
}
```

Stable since 1.41.0; const is nightly-only: `const_convert`.

Converts [`NonZero<u8>`](../non-zero-struct.md) 
to [`NonZero<u32>`](../non-zero-struct.md) losslessly.

## `From<NonZero<u8>>` for `NonZero<u64>`

```rust
impl From<NonZero<u8>> for NonZero<u64> {
    fn from(small: NonZero<u8>) -> Self;
}
```

Stable since 1.41.0; const is nightly-only: `const_convert`.

Converts [`NonZero<u8>`](../non-zero-struct.md) 
to [`NonZero<u64>`](../non-zero-struct.md) losslessly.

## `From<NonZero<u8>>` for `NonZero<u128>`

```rust
impl From<NonZero<u8>> for NonZero<u128> {
    fn from(small: NonZero<u8>) -> Self;
}
```

Stable since 1.41.0; const is nightly-only: `const_convert`.

Converts [`NonZero<u8>`](../non-zero-struct.md) 
to [`NonZero<u128>`](../non-zero-struct.md) losslessly.

## `From<NonZero<u8>>` for `NonZero<usize>`

```rust
impl From<NonZero<u8>> for NonZero<usize> {
    fn from(small: NonZero<u8>) -> Self;
}
```

Stable since 1.41.0; const is nightly-only: `const_convert`.

Converts [`NonZero<u8>`](../non-zero-struct.md) 
to [`NonZero<usize>`](../non-zero-struct.md) losslessly.

## `From<NonZero<u16>>` for `NonZero<u32>`

```rust
impl From<NonZero<u16>> for NonZero<u32> {
    fn from(small: NonZero<u16>) -> Self;
}
```

Stable since 1.41.0; const is nightly-only: `const_convert`.

Converts [`NonZero<u16>`](../non-zero-struct.md) 
to [`NonZero<u32>`](../non-zero-struct.md) losslessly.

## `From<NonZero<u16>>` for `NonZero<u64>`

```rust
impl From<NonZero<u16>> for NonZero<u64> {
    fn from(small: NonZero<u16>) -> Self;
}
```

Stable since 1.41.0; const is nightly-only: `const_convert`.

Converts [`NonZero<u16>`](../non-zero-struct.md) 
to [`NonZero<u64>`](../non-zero-struct.md) losslessly.

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L604).
