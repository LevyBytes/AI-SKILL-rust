# `NonZero` `TryFrom` between integer types: `u128` to `u16`, `u32`, `u64` and `usize`; `usize` to `u8`, `u16` and `u32`

## `TryFrom<NonZero<u128>>` for `NonZero<u16>`

```rust
impl TryFrom<NonZero<u128>> for NonZero<u16> {
    fn try_from(value: NonZero<u128>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<u128>`](../non-zero-struct.md) 
to [`NonZero<u16>`](../non-zero-struct.md).

## `TryFrom<NonZero<u128>>` for `NonZero<u32>`

```rust
impl TryFrom<NonZero<u128>> for NonZero<u32> {
    fn try_from(value: NonZero<u128>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<u128>`](../non-zero-struct.md) 
to [`NonZero<u32>`](../non-zero-struct.md).

## `TryFrom<NonZero<u128>>` for `NonZero<u64>`

```rust
impl TryFrom<NonZero<u128>> for NonZero<u64> {
    fn try_from(value: NonZero<u128>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<u128>`](../non-zero-struct.md) 
to [`NonZero<u64>`](../non-zero-struct.md).

## `TryFrom<NonZero<u128>>` for `NonZero<usize>`

```rust
impl TryFrom<NonZero<u128>> for NonZero<usize> {
    fn try_from(value: NonZero<u128>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<u128>`](../non-zero-struct.md) 
to [`NonZero<usize>`](../non-zero-struct.md).

## `TryFrom<NonZero<usize>>` for `NonZero<u8>`

```rust
impl TryFrom<NonZero<usize>> for NonZero<u8> {
    fn try_from(value: NonZero<usize>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<usize>`](../non-zero-struct.md) 
to [`NonZero<u8>`](../non-zero-struct.md).

## `TryFrom<NonZero<usize>>` for `NonZero<u16>`

```rust
impl TryFrom<NonZero<usize>> for NonZero<u16> {
    fn try_from(value: NonZero<usize>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<usize>`](../non-zero-struct.md) 
to [`NonZero<u16>`](../non-zero-struct.md).

## `TryFrom<NonZero<usize>>` for `NonZero<u32>`

```rust
impl TryFrom<NonZero<usize>> for NonZero<u32> {
    fn try_from(value: NonZero<usize>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<usize>`](../non-zero-struct.md) 
to [`NonZero<u32>`](../non-zero-struct.md).

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L701).
