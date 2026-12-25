# `i16`: fallible `TryFrom` conversions from the unsigned types `u32` through `u128` and into the unsigned types `u8` through `u32`

## `TryFrom<u32>` for `i16`

```rust
impl TryFrom<u32> for i16 {
    fn try_from(u: u32) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `i16::MAX`](../u128/try-into-i8-i16-i32-i64-i128.md#tryfromu128-for-i16).

## `TryFrom<u64>` for `i16`

```rust
impl TryFrom<u64> for i16 {
    fn try_from(u: u64) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `i16::MAX`](../u128/try-into-i8-i16-i32-i64-i128.md#tryfromu128-for-i16).

## `TryFrom<u128>` for `i16`

```rust
impl TryFrom<u128> for i16 {
    fn try_from(u: u128) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `i16::MAX`](../u128/try-into-i8-i16-i32-i64-i128.md#tryfromu128-for-i16).

## `TryFrom<i16>` for `u8`

```rust
impl TryFrom<i16> for u8 {
    fn try_from(u: i16) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is outside the range of the target type](../i8/try-from-i128-u8-u16-u32-u64.md#tryfromi128-for-i8).

## `TryFrom<i16>` for `u16`

```rust
impl TryFrom<i16> for u16 {
    fn try_from(u: i16) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is less than `u16::MIN`](../i8/try-from-u128-and-into-u8-u16-u32-u64.md#tryfromi8-for-u16).

## `TryFrom<i16>` for `u32`

```rust
impl TryFrom<i16> for u32 {
    fn try_from(u: i16) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is less than `u32::MIN`](../i8/try-from-u128-and-into-u8-u16-u32-u64.md#tryfromi8-for-u32).

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L491).
