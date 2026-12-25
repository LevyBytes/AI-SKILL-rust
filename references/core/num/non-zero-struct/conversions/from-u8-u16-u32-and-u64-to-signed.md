# `NonZero` `From` between integer types: `u8` to `isize`; `u16` to `i32`, `i64` and `i128`; `u32` to `i64` and `i128`; `u64` to `i128`

## `From<NonZero<u8>>` for `NonZero<isize>`

```rust
impl From<NonZero<u8>> for NonZero<isize> {
    fn from(small: NonZero<u8>) -> Self;
}
```

Stable since 1.41.0; const is nightly-only: `const_convert`.

Converts [`NonZero<u8>`](../non-zero-struct.md) 
to [`NonZero<isize>`](../non-zero-struct.md) losslessly.

## `From<NonZero<u16>>` for `NonZero<i32>`

```rust
impl From<NonZero<u16>> for NonZero<i32> {
    fn from(small: NonZero<u16>) -> Self;
}
```

Stable since 1.41.0; const is nightly-only: `const_convert`.

Converts [`NonZero<u16>`](../non-zero-struct.md) 
to [`NonZero<i32>`](../non-zero-struct.md) losslessly.

## `From<NonZero<u16>>` for `NonZero<i64>`

```rust
impl From<NonZero<u16>> for NonZero<i64> {
    fn from(small: NonZero<u16>) -> Self;
}
```

Stable since 1.41.0; const is nightly-only: `const_convert`.

Converts [`NonZero<u16>`](../non-zero-struct.md) 
to [`NonZero<i64>`](../non-zero-struct.md) losslessly.

## `From<NonZero<u16>>` for `NonZero<i128>`

```rust
impl From<NonZero<u16>> for NonZero<i128> {
    fn from(small: NonZero<u16>) -> Self;
}
```

Stable since 1.41.0; const is nightly-only: `const_convert`.

Converts [`NonZero<u16>`](../non-zero-struct.md) 
to [`NonZero<i128>`](../non-zero-struct.md) losslessly.

## `From<NonZero<u32>>` for `NonZero<i64>`

```rust
impl From<NonZero<u32>> for NonZero<i64> {
    fn from(small: NonZero<u32>) -> Self;
}
```

Stable since 1.41.0; const is nightly-only: `const_convert`.

Converts [`NonZero<u32>`](../non-zero-struct.md) 
to [`NonZero<i64>`](../non-zero-struct.md) losslessly.

## `From<NonZero<u32>>` for `NonZero<i128>`

```rust
impl From<NonZero<u32>> for NonZero<i128> {
    fn from(small: NonZero<u32>) -> Self;
}
```

Stable since 1.41.0; const is nightly-only: `const_convert`.

Converts [`NonZero<u32>`](../non-zero-struct.md) 
to [`NonZero<i128>`](../non-zero-struct.md) losslessly.

## `From<NonZero<u64>>` for `NonZero<i128>`

```rust
impl From<NonZero<u64>> for NonZero<i128> {
    fn from(small: NonZero<u64>) -> Self;
}
```

Stable since 1.41.0; const is nightly-only: `const_convert`.

Converts [`NonZero<u64>`](../non-zero-struct.md) 
to [`NonZero<i128>`](../non-zero-struct.md) losslessly.

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L636).
