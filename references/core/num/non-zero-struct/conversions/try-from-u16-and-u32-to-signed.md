# `NonZero` `TryFrom` between integer types: `u16` to `i8`, `i16` and `isize`; `u32` to `i8`, `i16`, `i32` and `isize`

## `TryFrom<NonZero<u16>>` for `NonZero<i8>`

```rust
impl TryFrom<NonZero<u16>> for NonZero<i8> {
    fn try_from(value: NonZero<u16>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<u16>`](../non-zero-struct.md) 
to [`NonZero<i8>`](../non-zero-struct.md).

## `TryFrom<NonZero<u16>>` for `NonZero<i16>`

```rust
impl TryFrom<NonZero<u16>> for NonZero<i16> {
    fn try_from(value: NonZero<u16>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<u16>`](../non-zero-struct.md) 
to [`NonZero<i16>`](../non-zero-struct.md).

## `TryFrom<NonZero<u16>>` for `NonZero<isize>`

```rust
impl TryFrom<NonZero<u16>> for NonZero<isize> {
    fn try_from(value: NonZero<u16>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<u16>`](../non-zero-struct.md) 
to [`NonZero<isize>`](../non-zero-struct.md).

## `TryFrom<NonZero<u32>>` for `NonZero<i8>`

```rust
impl TryFrom<NonZero<u32>> for NonZero<i8> {
    fn try_from(value: NonZero<u32>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<u32>`](../non-zero-struct.md) 
to [`NonZero<i8>`](../non-zero-struct.md).

## `TryFrom<NonZero<u32>>` for `NonZero<i16>`

```rust
impl TryFrom<NonZero<u32>> for NonZero<i16> {
    fn try_from(value: NonZero<u32>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<u32>`](../non-zero-struct.md) 
to [`NonZero<i16>`](../non-zero-struct.md).

## `TryFrom<NonZero<u32>>` for `NonZero<i32>`

```rust
impl TryFrom<NonZero<u32>> for NonZero<i32> {
    fn try_from(value: NonZero<u32>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<u32>`](../non-zero-struct.md) 
to [`NonZero<i32>`](../non-zero-struct.md).

## `TryFrom<NonZero<u32>>` for `NonZero<isize>`

```rust
impl TryFrom<NonZero<u32>> for NonZero<isize> {
    fn try_from(value: NonZero<u32>) -> Result<Self, Self::Error>;
}
```

Stable since 1.49.0; const is nightly-only: `const_convert`.

Attempts to convert [`NonZero<u32>`](../non-zero-struct.md) 
to [`NonZero<isize>`](../non-zero-struct.md).

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L713).
