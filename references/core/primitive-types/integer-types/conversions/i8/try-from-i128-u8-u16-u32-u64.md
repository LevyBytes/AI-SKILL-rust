# `i8`: fallible `TryFrom` conversions from `i128` and the unsigned types `u8` through `u64`

## `TryFrom<i128>` for `i8`

```rust
impl TryFrom<i128> for i8 {
    fn try_from(u: i128) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This returns an error if the source value
is outside of the range of the target type.

## `TryFrom<u8>` for `i8`

```rust
impl TryFrom<u8> for i8 {
    fn try_from(u: u8) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This returns an error if the source value
is greater than [`i8::MAX`](../../max.md#max).

## `TryFrom<u16>` for `i8`

```rust
impl TryFrom<u16> for i8 {
    fn try_from(u: u16) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This returns an error if the source value
is greater than [`i8::MAX`](../../max.md#max).

## `TryFrom<u32>` for `i8`

```rust
impl TryFrom<u32> for i8 {
    fn try_from(u: u32) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This returns an error if the source value
is greater than [`i8::MAX`](../../max.md#max).

## `TryFrom<u64>` for `i8`

```rust
impl TryFrom<u64> for i8 {
    fn try_from(u: u64) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This returns an error if the source value
is greater than [`i8::MAX`](../../max.md#max).

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L486).
