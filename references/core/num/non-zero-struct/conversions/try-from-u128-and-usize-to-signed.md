# `NonZero` `TryFrom` between integer types: `u128` to `i32`, `i64`, `i128` and `isize`; `usize` to `i8`, `i16` and `i32`

## `TryFrom<NonZero<u128>>` for `NonZero<i32>`

```rust
impl TryFrom<NonZero<u128>> for NonZero<i32> {
    fn try_from(value: NonZero<u128>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<u128>`](../non-zero-struct.md) 
to [`NonZero<i32>`](../non-zero-struct.md).

## `TryFrom<NonZero<u128>>` for `NonZero<i64>`

```rust
impl TryFrom<NonZero<u128>> for NonZero<i64> {
    fn try_from(value: NonZero<u128>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<u128>`](../non-zero-struct.md) 
to [`NonZero<i64>`](../non-zero-struct.md).

## `TryFrom<NonZero<u128>>` for `NonZero<i128>`

```rust
impl TryFrom<NonZero<u128>> for NonZero<i128> {
    fn try_from(value: NonZero<u128>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<u128>`](../non-zero-struct.md) 
to [`NonZero<i128>`](../non-zero-struct.md).

## `TryFrom<NonZero<u128>>` for `NonZero<isize>`

```rust
impl TryFrom<NonZero<u128>> for NonZero<isize> {
    fn try_from(value: NonZero<u128>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<u128>`](../non-zero-struct.md) 
to [`NonZero<isize>`](../non-zero-struct.md).

## `TryFrom<NonZero<usize>>` for `NonZero<i8>`

```rust
impl TryFrom<NonZero<usize>> for NonZero<i8> {
    fn try_from(value: NonZero<usize>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<usize>`](../non-zero-struct.md) 
to [`NonZero<i8>`](../non-zero-struct.md).

## `TryFrom<NonZero<usize>>` for `NonZero<i16>`

```rust
impl TryFrom<NonZero<usize>> for NonZero<i16> {
    fn try_from(value: NonZero<usize>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<usize>`](../non-zero-struct.md) 
to [`NonZero<i16>`](../non-zero-struct.md).

## `TryFrom<NonZero<usize>>` for `NonZero<i32>`

```rust
impl TryFrom<NonZero<usize>> for NonZero<i32> {
    fn try_from(value: NonZero<usize>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<usize>`](../non-zero-struct.md) 
to [`NonZero<i32>`](../non-zero-struct.md).

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L716).
