# `u128`: fallible `TryFrom` conversions into the signed types `i8` through `i128`

## `TryFrom<u128>` for `i8`

```rust
impl TryFrom<u128> for i8 {
    fn try_from(u: u128) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `i8::MAX`](../i8/try-from-i128-u8-u16-u32-u64.md#tryfromu8-for-i8).

## `TryFrom<u128>` for `i16`

```rust
impl TryFrom<u128> for i16 {
    fn try_from(u: u128) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This returns an error if the source value
is greater than [`i16::MAX`](../../max.md#max).

## `TryFrom<u128>` for `i32`

```rust
impl TryFrom<u128> for i32 {
    fn try_from(u: u128) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This returns an error if the source value
is greater than [`i32::MAX`](../../max.md#max).

## `TryFrom<u128>` for `i64`

```rust
impl TryFrom<u128> for i64 {
    fn try_from(u: u128) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This returns an error if the source value
is greater than [`i64::MAX`](../../max.md#max).

## `TryFrom<u128>` for `i128`

```rust
impl TryFrom<u128> for i128 {
    fn try_from(u: u128) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This returns an error if the source value
is greater than [`i128::MAX`](../../max.md#max).

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L493).
