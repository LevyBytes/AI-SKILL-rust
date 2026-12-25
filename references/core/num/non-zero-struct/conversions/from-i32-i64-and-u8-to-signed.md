# `NonZero` `From` between integer types: `i32` to `i64` and `i128`; `i64` to `i128`; `u8` to `i16`, `i32`, `i64` and `i128`

## `From<NonZero<i32>>` for `NonZero<i64>`

```rust
impl From<NonZero<i32>> for NonZero<i64> {
    fn from(small: NonZero<i32>) -> Self;
}
```

Stable since 1.41.0; const is nightly-only: `const_convert`.

Converts [`NonZero<i32>`](../non-zero-struct.md) 
to [`NonZero<i64>`](../non-zero-struct.md) losslessly.

## `From<NonZero<i32>>` for `NonZero<i128>`

```rust
impl From<NonZero<i32>> for NonZero<i128> {
    fn from(small: NonZero<i32>) -> Self;
}
```

Stable since 1.41.0; const is nightly-only: `const_convert`.

Converts [`NonZero<i32>`](../non-zero-struct.md) 
to [`NonZero<i128>`](../non-zero-struct.md) losslessly.

## `From<NonZero<i64>>` for `NonZero<i128>`

```rust
impl From<NonZero<i64>> for NonZero<i128> {
    fn from(small: NonZero<i64>) -> Self;
}
```

Stable since 1.41.0; const is nightly-only: `const_convert`.

Converts [`NonZero<i64>`](../non-zero-struct.md) 
to [`NonZero<i128>`](../non-zero-struct.md) losslessly.

## `From<NonZero<u8>>` for `NonZero<i16>`

```rust
impl From<NonZero<u8>> for NonZero<i16> {
    fn from(small: NonZero<u8>) -> Self;
}
```

Stable since 1.41.0; const is nightly-only: `const_convert`.

Converts [`NonZero<u8>`](../non-zero-struct.md) 
to [`NonZero<i16>`](../non-zero-struct.md) losslessly.

## `From<NonZero<u8>>` for `NonZero<i32>`

```rust
impl From<NonZero<u8>> for NonZero<i32> {
    fn from(small: NonZero<u8>) -> Self;
}
```

Stable since 1.41.0; const is nightly-only: `const_convert`.

Converts [`NonZero<u8>`](../non-zero-struct.md) 
to [`NonZero<i32>`](../non-zero-struct.md) losslessly.

## `From<NonZero<u8>>` for `NonZero<i64>`

```rust
impl From<NonZero<u8>> for NonZero<i64> {
    fn from(small: NonZero<u8>) -> Self;
}
```

Stable since 1.41.0; const is nightly-only: `const_convert`.

Converts [`NonZero<u8>`](../non-zero-struct.md) 
to [`NonZero<i64>`](../non-zero-struct.md) losslessly.

## `From<NonZero<u8>>` for `NonZero<i128>`

```rust
impl From<NonZero<u8>> for NonZero<i128> {
    fn from(small: NonZero<u8>) -> Self;
}
```

Stable since 1.41.0; const is nightly-only: `const_convert`.

Converts [`NonZero<u8>`](../non-zero-struct.md) 
to [`NonZero<i128>`](../non-zero-struct.md) losslessly.

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L627).
