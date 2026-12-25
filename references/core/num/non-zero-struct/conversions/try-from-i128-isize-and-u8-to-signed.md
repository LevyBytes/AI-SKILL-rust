# `NonZero` `TryFrom` between integer types: `i128` to `isize`; `isize` to `i8`, `i16`, `i32`, `i64` and `i128`; `u8` to `i8`

## `TryFrom<NonZero<i128>>` for `NonZero<isize>`

```rust
impl TryFrom<NonZero<i128>> for NonZero<isize> {
    fn try_from(value: NonZero<i128>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<i128>`](../non-zero-struct.md) 
to [`NonZero<isize>`](../non-zero-struct.md).

## `TryFrom<NonZero<isize>>` for `NonZero<i8>`

```rust
impl TryFrom<NonZero<isize>> for NonZero<i8> {
    fn try_from(value: NonZero<isize>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<isize>`](../non-zero-struct.md) 
to [`NonZero<i8>`](../non-zero-struct.md).

## `TryFrom<NonZero<isize>>` for `NonZero<i16>`

```rust
impl TryFrom<NonZero<isize>> for NonZero<i16> {
    fn try_from(value: NonZero<isize>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<isize>`](../non-zero-struct.md) 
to [`NonZero<i16>`](../non-zero-struct.md).

## `TryFrom<NonZero<isize>>` for `NonZero<i32>`

```rust
impl TryFrom<NonZero<isize>> for NonZero<i32> {
    fn try_from(value: NonZero<isize>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<isize>`](../non-zero-struct.md) 
to [`NonZero<i32>`](../non-zero-struct.md).

## `TryFrom<NonZero<isize>>` for `NonZero<i64>`

```rust
impl TryFrom<NonZero<isize>> for NonZero<i64> {
    fn try_from(value: NonZero<isize>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<isize>`](../non-zero-struct.md) 
to [`NonZero<i64>`](../non-zero-struct.md).

## `TryFrom<NonZero<isize>>` for `NonZero<i128>`

```rust
impl TryFrom<NonZero<isize>> for NonZero<i128> {
    fn try_from(value: NonZero<isize>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<isize>`](../non-zero-struct.md) 
to [`NonZero<i128>`](../non-zero-struct.md).

## `TryFrom<NonZero<u8>>` for `NonZero<i8>`

```rust
impl TryFrom<NonZero<u8>> for NonZero<i8> {
    fn try_from(value: NonZero<u8>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<u8>`](../non-zero-struct.md) 
to [`NonZero<i8>`](../non-zero-struct.md).

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L708).
