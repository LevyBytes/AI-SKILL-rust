# `NonZero<T>` from the primitive types `u8`, `u16`, `u32`, `u64`, `u128`, `usize` and `i8` with `TryFrom`

## `TryFrom<u8>` for `NonZero<u8>`

```rust
impl TryFrom<u8> for NonZero<u8> {
    fn try_from(value: u8) -> Result<Self, Self::Error>;
}
```

Stable since 1.46.0; const is nightly-only: `const_convert`.

Attempts to convert [`u8`](../../../primitive-types/integer-types/unsigned-types.md) 
to [`NonZero<u8>`](../non-zero-struct.md).

## `TryFrom<u16>` for `NonZero<u16>`

```rust
impl TryFrom<u16> for NonZero<u16> {
    fn try_from(value: u16) -> Result<Self, Self::Error>;
}
```

Stable since 1.46.0; const is nightly-only: `const_convert`.

Attempts to convert [`u16`](../../../primitive-types/integer-types/unsigned-types.md) 
to [`NonZero<u16>`](../non-zero-struct.md).

## `TryFrom<u32>` for `NonZero<u32>`

```rust
impl TryFrom<u32> for NonZero<u32> {
    fn try_from(value: u32) -> Result<Self, Self::Error>;
}
```

Stable since 1.46.0; const is nightly-only: `const_convert`.

Attempts to convert [`u32`](../../../primitive-types/integer-types/unsigned-types.md) 
to [`NonZero<u32>`](../non-zero-struct.md).

## `TryFrom<u64>` for `NonZero<u64>`

```rust
impl TryFrom<u64> for NonZero<u64> {
    fn try_from(value: u64) -> Result<Self, Self::Error>;
}
```

Stable since 1.46.0; const is nightly-only: `const_convert`.

Attempts to convert [`u64`](../../../primitive-types/integer-types/unsigned-types.md) 
to [`NonZero<u64>`](../non-zero-struct.md).

## `TryFrom<u128>` for `NonZero<u128>`

```rust
impl TryFrom<u128> for NonZero<u128> {
    fn try_from(value: u128) -> Result<Self, Self::Error>;
}
```

Stable since 1.46.0; const is nightly-only: `const_convert`.

Attempts to convert [`u128`](../../../primitive-types/integer-types/unsigned-types.md) 
to [`NonZero<u128>`](../non-zero-struct.md).

## `TryFrom<usize>` for `NonZero<usize>`

```rust
impl TryFrom<usize> for NonZero<usize> {
    fn try_from(value: usize) -> Result<Self, Self::Error>;
}
```

Stable since 1.46.0; const is nightly-only: `const_convert`.

Attempts to convert [`usize`](../../../primitive-types/integer-types/unsigned-types.md) 
to [`NonZero<usize>`](../non-zero-struct.md).

## `TryFrom<i8>` for `NonZero<i8>`

```rust
impl TryFrom<i8> for NonZero<i8> {
    fn try_from(value: i8) -> Result<Self, Self::Error>;
}
```

Stable since 1.46.0; const is nightly-only: `const_convert`.

Attempts to convert [`i8`](../../../primitive-types/integer-types/signed-types.md) 
to [`NonZero<i8>`](../non-zero-struct.md).

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L664).
