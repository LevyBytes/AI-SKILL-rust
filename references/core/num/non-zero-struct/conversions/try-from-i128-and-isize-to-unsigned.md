# `NonZero` `TryFrom` between integer types: `i128` to `u16`, `u32`, `u64`, `u128` and `usize`; `isize` to `u8` and `u16`

## `TryFrom<NonZero<i128>>` for `NonZero<u16>`

```rust
impl TryFrom<NonZero<i128>> for NonZero<u16> {
    fn try_from(value: NonZero<i128>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<i128>`](../non-zero-struct.md) 
to [`NonZero<u16>`](../non-zero-struct.md).

## `TryFrom<NonZero<i128>>` for `NonZero<u32>`

```rust
impl TryFrom<NonZero<i128>> for NonZero<u32> {
    fn try_from(value: NonZero<i128>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<i128>`](../non-zero-struct.md) 
to [`NonZero<u32>`](../non-zero-struct.md).

## `TryFrom<NonZero<i128>>` for `NonZero<u64>`

```rust
impl TryFrom<NonZero<i128>> for NonZero<u64> {
    fn try_from(value: NonZero<i128>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<i128>`](../non-zero-struct.md) 
to [`NonZero<u64>`](../non-zero-struct.md).

## `TryFrom<NonZero<i128>>` for `NonZero<u128>`

```rust
impl TryFrom<NonZero<i128>> for NonZero<u128> {
    fn try_from(value: NonZero<i128>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<i128>`](../non-zero-struct.md) 
to [`NonZero<u128>`](../non-zero-struct.md).

## `TryFrom<NonZero<i128>>` for `NonZero<usize>`

```rust
impl TryFrom<NonZero<i128>> for NonZero<usize> {
    fn try_from(value: NonZero<i128>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<i128>`](../non-zero-struct.md) 
to [`NonZero<usize>`](../non-zero-struct.md).

## `TryFrom<NonZero<isize>>` for `NonZero<u8>`

```rust
impl TryFrom<NonZero<isize>> for NonZero<u8> {
    fn try_from(value: NonZero<isize>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<isize>`](../non-zero-struct.md) 
to [`NonZero<u8>`](../non-zero-struct.md).

## `TryFrom<NonZero<isize>>` for `NonZero<u16>`

```rust
impl TryFrom<NonZero<isize>> for NonZero<u16> {
    fn try_from(value: NonZero<isize>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<isize>`](../non-zero-struct.md) 
to [`NonZero<u16>`](../non-zero-struct.md).

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L724).
