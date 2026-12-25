# `NonZero` `TryFrom` between integer types: `usize` to `i64`, `i128` and `isize`; `i8` to `u8`, `u16`, `u32` and `u64`

## `TryFrom<NonZero<usize>>` for `NonZero<i64>`

```rust
impl TryFrom<NonZero<usize>> for NonZero<i64> {
    fn try_from(value: NonZero<usize>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<usize>`](../non-zero-struct.md) 
to [`NonZero<i64>`](../non-zero-struct.md).

## `TryFrom<NonZero<usize>>` for `NonZero<i128>`

```rust
impl TryFrom<NonZero<usize>> for NonZero<i128> {
    fn try_from(value: NonZero<usize>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<usize>`](../non-zero-struct.md) 
to [`NonZero<i128>`](../non-zero-struct.md).

## `TryFrom<NonZero<usize>>` for `NonZero<isize>`

```rust
impl TryFrom<NonZero<usize>> for NonZero<isize> {
    fn try_from(value: NonZero<usize>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<usize>`](../non-zero-struct.md) 
to [`NonZero<isize>`](../non-zero-struct.md).

## `TryFrom<NonZero<i8>>` for `NonZero<u8>`

```rust
impl TryFrom<NonZero<i8>> for NonZero<u8> {
    fn try_from(value: NonZero<i8>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<i8>`](../non-zero-struct.md) 
to [`NonZero<u8>`](../non-zero-struct.md).

## `TryFrom<NonZero<i8>>` for `NonZero<u16>`

```rust
impl TryFrom<NonZero<i8>> for NonZero<u16> {
    fn try_from(value: NonZero<i8>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<i8>`](../non-zero-struct.md) 
to [`NonZero<u16>`](../non-zero-struct.md).

## `TryFrom<NonZero<i8>>` for `NonZero<u32>`

```rust
impl TryFrom<NonZero<i8>> for NonZero<u32> {
    fn try_from(value: NonZero<i8>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<i8>`](../non-zero-struct.md) 
to [`NonZero<u32>`](../non-zero-struct.md).

## `TryFrom<NonZero<i8>>` for `NonZero<u64>`

```rust
impl TryFrom<NonZero<i8>> for NonZero<u64> {
    fn try_from(value: NonZero<i8>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<i8>`](../non-zero-struct.md) 
to [`NonZero<u64>`](../non-zero-struct.md).

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L717).
