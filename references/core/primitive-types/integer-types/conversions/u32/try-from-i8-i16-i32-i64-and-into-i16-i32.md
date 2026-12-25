# `u32`: fallible `TryFrom` conversions from the signed types `i8` through `i64` and into `i16` and `i32`

## `TryFrom<u32>` for `i16`

```rust
impl TryFrom<u32> for i16 {
    fn try_from(u: u32) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `i16::MAX`](../u128/try-into-i8-i16-i32-i64-i128.md#tryfromu128-for-i16).

## `TryFrom<u32>` for `i32`

```rust
impl TryFrom<u32> for i32 {
    fn try_from(u: u32) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `i32::MAX`](../u128/try-into-i8-i16-i32-i64-i128.md#tryfromu128-for-i32).

## `TryFrom<i8>` for `u32`

```rust
impl TryFrom<i8> for u32 {
    fn try_from(u: i8) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is less than `u32::MIN`](../i8/try-from-u128-and-into-u8-u16-u32-u64.md#tryfromi8-for-u32).

## `TryFrom<i16>` for `u32`

```rust
impl TryFrom<i16> for u32 {
    fn try_from(u: i16) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is less than `u32::MIN`](../i8/try-from-u128-and-into-u8-u16-u32-u64.md#tryfromi8-for-u32).

## `TryFrom<i32>` for `u32`

```rust
impl TryFrom<i32> for u32 {
    fn try_from(u: i32) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is less than `u32::MIN`](../i8/try-from-u128-and-into-u8-u16-u32-u64.md#tryfromi8-for-u32).

## `TryFrom<i64>` for `u32`

```rust
impl TryFrom<i64> for u32 {
    fn try_from(u: i64) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is outside the range of the target type](../i8/try-from-i128-u8-u16-u32-u64.md#tryfromi128-for-i8).

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L491).
