# `NonZero` `TryFrom` between integer types: `u32` to `u16` and `usize`; `u64` to `u8`, `u16`, `u32` and `usize`; `u128` to `u8`

## `TryFrom<NonZero<u32>>` for `NonZero<u16>`

```rust
impl TryFrom<NonZero<u32>> for NonZero<u16> {
    fn try_from(value: NonZero<u32>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<u32>`](../non-zero-struct.md) 
to [`NonZero<u16>`](../non-zero-struct.md).

## `TryFrom<NonZero<u32>>` for `NonZero<usize>`

```rust
impl TryFrom<NonZero<u32>> for NonZero<usize> {
    fn try_from(value: NonZero<u32>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<u32>`](../non-zero-struct.md) 
to [`NonZero<usize>`](../non-zero-struct.md).

## `TryFrom<NonZero<u64>>` for `NonZero<u8>`

```rust
impl TryFrom<NonZero<u64>> for NonZero<u8> {
    fn try_from(value: NonZero<u64>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<u64>`](../non-zero-struct.md) 
to [`NonZero<u8>`](../non-zero-struct.md).

## `TryFrom<NonZero<u64>>` for `NonZero<u16>`

```rust
impl TryFrom<NonZero<u64>> for NonZero<u16> {
    fn try_from(value: NonZero<u64>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<u64>`](../non-zero-struct.md) 
to [`NonZero<u16>`](../non-zero-struct.md).

## `TryFrom<NonZero<u64>>` for `NonZero<u32>`

```rust
impl TryFrom<NonZero<u64>> for NonZero<u32> {
    fn try_from(value: NonZero<u64>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<u64>`](../non-zero-struct.md) 
to [`NonZero<u32>`](../non-zero-struct.md).

## `TryFrom<NonZero<u64>>` for `NonZero<usize>`

```rust
impl TryFrom<NonZero<u64>> for NonZero<usize> {
    fn try_from(value: NonZero<u64>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<u64>`](../non-zero-struct.md) 
to [`NonZero<usize>`](../non-zero-struct.md).

## `TryFrom<NonZero<u128>>` for `NonZero<u8>`

```rust
impl TryFrom<NonZero<u128>> for NonZero<u8> {
    fn try_from(value: NonZero<u128>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<u128>`](../non-zero-struct.md) 
to [`NonZero<u8>`](../non-zero-struct.md).

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L699).
