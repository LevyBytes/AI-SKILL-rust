# `NonZero` `TryFrom` between integer types: `usize` to `u64` and `u128`; `i16` to `i8`; `i32` to `i8`, `i16` and `isize`; `i64` to `i8`

## `TryFrom<NonZero<usize>>` for `NonZero<u64>`

```rust
impl TryFrom<NonZero<usize>> for NonZero<u64> {
    fn try_from(value: NonZero<usize>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<usize>`](../non-zero-struct.md) 
to [`NonZero<u64>`](../non-zero-struct.md).

## `TryFrom<NonZero<usize>>` for `NonZero<u128>`

```rust
impl TryFrom<NonZero<usize>> for NonZero<u128> {
    fn try_from(value: NonZero<usize>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<usize>`](../non-zero-struct.md) 
to [`NonZero<u128>`](../non-zero-struct.md).

## `TryFrom<NonZero<i16>>` for `NonZero<i8>`

```rust
impl TryFrom<NonZero<i16>> for NonZero<i8> {
    fn try_from(value: NonZero<i16>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<i16>`](../non-zero-struct.md) 
to [`NonZero<i8>`](../non-zero-struct.md).

## `TryFrom<NonZero<i32>>` for `NonZero<i8>`

```rust
impl TryFrom<NonZero<i32>> for NonZero<i8> {
    fn try_from(value: NonZero<i32>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<i32>`](../non-zero-struct.md) 
to [`NonZero<i8>`](../non-zero-struct.md).

## `TryFrom<NonZero<i32>>` for `NonZero<i16>`

```rust
impl TryFrom<NonZero<i32>> for NonZero<i16> {
    fn try_from(value: NonZero<i32>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<i32>`](../non-zero-struct.md) 
to [`NonZero<i16>`](../non-zero-struct.md).

## `TryFrom<NonZero<i32>>` for `NonZero<isize>`

```rust
impl TryFrom<NonZero<i32>> for NonZero<isize> {
    fn try_from(value: NonZero<i32>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<i32>`](../non-zero-struct.md) 
to [`NonZero<isize>`](../non-zero-struct.md).

## `TryFrom<NonZero<i64>>` for `NonZero<i8>`

```rust
impl TryFrom<NonZero<i64>> for NonZero<i8> {
    fn try_from(value: NonZero<i64>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<i64>`](../non-zero-struct.md) 
to [`NonZero<i8>`](../non-zero-struct.md).

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L702).
