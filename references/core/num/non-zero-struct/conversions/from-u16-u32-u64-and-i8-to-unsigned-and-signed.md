# `NonZero` `From` between integer types: `u16` to `u128` and `usize`; `u32` to `u64` and `u128`; `u64` to `u128`; `i8` to `i16` and `i32`

## `From<NonZero<u16>>` for `NonZero<u128>`

```rust
impl From<NonZero<u16>> for NonZero<u128> {
    fn from(small: NonZero<u16>) -> Self;
}
```

Stable since 1.41.0; const is nightly-only: `const_convert`.

Converts [`NonZero<u16>`](../non-zero-struct.md) 
to [`NonZero<u128>`](../non-zero-struct.md) losslessly.

## `From<NonZero<u16>>` for `NonZero<usize>`

```rust
impl From<NonZero<u16>> for NonZero<usize> {
    fn from(small: NonZero<u16>) -> Self;
}
```

Stable since 1.41.0; const is nightly-only: `const_convert`.

Converts [`NonZero<u16>`](../non-zero-struct.md) 
to [`NonZero<usize>`](../non-zero-struct.md) losslessly.

## `From<NonZero<u32>>` for `NonZero<u64>`

```rust
impl From<NonZero<u32>> for NonZero<u64> {
    fn from(small: NonZero<u32>) -> Self;
}
```

Stable since 1.41.0; const is nightly-only: `const_convert`.

Converts [`NonZero<u32>`](../non-zero-struct.md) 
to [`NonZero<u64>`](../non-zero-struct.md) losslessly.

## `From<NonZero<u32>>` for `NonZero<u128>`

```rust
impl From<NonZero<u32>> for NonZero<u128> {
    fn from(small: NonZero<u32>) -> Self;
}
```

Stable since 1.41.0; const is nightly-only: `const_convert`.

Converts [`NonZero<u32>`](../non-zero-struct.md) 
to [`NonZero<u128>`](../non-zero-struct.md) losslessly.

## `From<NonZero<u64>>` for `NonZero<u128>`

```rust
impl From<NonZero<u64>> for NonZero<u128> {
    fn from(small: NonZero<u64>) -> Self;
}
```

Stable since 1.41.0; const is nightly-only: `const_convert`.

Converts [`NonZero<u64>`](../non-zero-struct.md) 
to [`NonZero<u128>`](../non-zero-struct.md) losslessly.

## `From<NonZero<i8>>` for `NonZero<i16>`

```rust
impl From<NonZero<i8>> for NonZero<i16> {
    fn from(small: NonZero<i8>) -> Self;
}
```

Stable since 1.41.0; const is nightly-only: `const_convert`.

Converts [`NonZero<i8>`](../non-zero-struct.md) 
to [`NonZero<i16>`](../non-zero-struct.md) losslessly.

## `From<NonZero<i8>>` for `NonZero<i32>`

```rust
impl From<NonZero<i8>> for NonZero<i32> {
    fn from(small: NonZero<i8>) -> Self;
}
```

Stable since 1.41.0; const is nightly-only: `const_convert`.

Converts [`NonZero<i8>`](../non-zero-struct.md) 
to [`NonZero<i32>`](../non-zero-struct.md) losslessly.

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L611).
