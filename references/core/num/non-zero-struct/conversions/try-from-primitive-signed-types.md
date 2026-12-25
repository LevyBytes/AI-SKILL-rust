# `NonZero<T>` from the primitive types `i16`, `i32`, `i64`, `i128` and `isize` with `TryFrom`, and `NonZero<u16>` and `NonZero<u32>` to `NonZero<u8>`

## `TryFrom<i16>` for `NonZero<i16>`

```rust
impl TryFrom<i16> for NonZero<i16> {
    fn try_from(value: i16) -> Result<Self, Self::Error>;
}
```

Stable since 1.46.0; const is nightly-only: `const_convert`.

Attempts to convert [`i16`](../../../primitive-types/integer-types/signed-types.md) 
to [`NonZero<i16>`](../non-zero-struct.md).

## `TryFrom<i32>` for `NonZero<i32>`

```rust
impl TryFrom<i32> for NonZero<i32> {
    fn try_from(value: i32) -> Result<Self, Self::Error>;
}
```

Stable since 1.46.0; const is nightly-only: `const_convert`.

Attempts to convert [`i32`](../../../primitive-types/integer-types/signed-types.md) 
to [`NonZero<i32>`](../non-zero-struct.md).

## `TryFrom<i64>` for `NonZero<i64>`

```rust
impl TryFrom<i64> for NonZero<i64> {
    fn try_from(value: i64) -> Result<Self, Self::Error>;
}
```

Stable since 1.46.0; const is nightly-only: `const_convert`.

Attempts to convert [`i64`](../../../primitive-types/integer-types/signed-types.md) 
to [`NonZero<i64>`](../non-zero-struct.md).

## `TryFrom<i128>` for `NonZero<i128>`

```rust
impl TryFrom<i128> for NonZero<i128> {
    fn try_from(value: i128) -> Result<Self, Self::Error>;
}
```

Stable since 1.46.0; const is nightly-only: `const_convert`.

Attempts to convert [`i128`](../../../primitive-types/integer-types/c-abi-compatibility.md) 
to [`NonZero<i128>`](../non-zero-struct.md).

## `TryFrom<isize>` for `NonZero<isize>`

```rust
impl TryFrom<isize> for NonZero<isize> {
    fn try_from(value: isize) -> Result<Self, Self::Error>;
}
```

Stable since 1.46.0; const is nightly-only: `const_convert`.

Attempts to convert [`isize`](../../../primitive-types/integer-types/signed-types.md) 
to [`NonZero<isize>`](../non-zero-struct.md).

## `TryFrom<NonZero<u16>>` for `NonZero<u8>`

```rust
impl TryFrom<NonZero<u16>> for NonZero<u8> {
    fn try_from(value: NonZero<u16>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<u16>`](../non-zero-struct.md) 
to [`NonZero<u8>`](../non-zero-struct.md).

## `TryFrom<NonZero<u32>>` for `NonZero<u8>`

```rust
impl TryFrom<NonZero<u32>> for NonZero<u8> {
    fn try_from(value: NonZero<u32>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<u32>`](../non-zero-struct.md) 
to [`NonZero<u8>`](../non-zero-struct.md).

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L671).
