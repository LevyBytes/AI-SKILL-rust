# `NonZero` `From` between integer types: `i8` to `i64`, `i128` and `isize`; `i16` to `i32`, `i64`, `i128` and `isize`

## `From<NonZero<i8>>` for `NonZero<i64>`

```rust
impl From<NonZero<i8>> for NonZero<i64> {
    fn from(small: NonZero<i8>) -> Self;
}
```

Stable since 1.41.0; const is nightly-only: `const_convert`.

Converts [`NonZero<i8>`](../non-zero-struct.md) 
to [`NonZero<i64>`](../non-zero-struct.md) losslessly.

## `From<NonZero<i8>>` for `NonZero<i128>`

```rust
impl From<NonZero<i8>> for NonZero<i128> {
    fn from(small: NonZero<i8>) -> Self;
}
```

Stable since 1.41.0; const is nightly-only: `const_convert`.

Converts [`NonZero<i8>`](../non-zero-struct.md) 
to [`NonZero<i128>`](../non-zero-struct.md) losslessly.

## `From<NonZero<i8>>` for `NonZero<isize>`

```rust
impl From<NonZero<i8>> for NonZero<isize> {
    fn from(small: NonZero<i8>) -> Self;
}
```

Stable since 1.41.0; const is nightly-only: `const_convert`.

Converts [`NonZero<i8>`](../non-zero-struct.md) 
to [`NonZero<isize>`](../non-zero-struct.md) losslessly.

## `From<NonZero<i16>>` for `NonZero<i32>`

```rust
impl From<NonZero<i16>> for NonZero<i32> {
    fn from(small: NonZero<i16>) -> Self;
}
```

Stable since 1.41.0; const is nightly-only: `const_convert`.

Converts [`NonZero<i16>`](../non-zero-struct.md) 
to [`NonZero<i32>`](../non-zero-struct.md) losslessly.

## `From<NonZero<i16>>` for `NonZero<i64>`

```rust
impl From<NonZero<i16>> for NonZero<i64> {
    fn from(small: NonZero<i16>) -> Self;
}
```

Stable since 1.41.0; const is nightly-only: `const_convert`.

Converts [`NonZero<i16>`](../non-zero-struct.md) 
to [`NonZero<i64>`](../non-zero-struct.md) losslessly.

## `From<NonZero<i16>>` for `NonZero<i128>`

```rust
impl From<NonZero<i16>> for NonZero<i128> {
    fn from(small: NonZero<i16>) -> Self;
}
```

Stable since 1.41.0; const is nightly-only: `const_convert`.

Converts [`NonZero<i16>`](../non-zero-struct.md) 
to [`NonZero<i128>`](../non-zero-struct.md) losslessly.

## `From<NonZero<i16>>` for `NonZero<isize>`

```rust
impl From<NonZero<i16>> for NonZero<isize> {
    fn from(small: NonZero<i16>) -> Self;
}
```

Stable since 1.41.0; const is nightly-only: `const_convert`.

Converts [`NonZero<i16>`](../non-zero-struct.md) 
to [`NonZero<isize>`](../non-zero-struct.md) losslessly.

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L620).
