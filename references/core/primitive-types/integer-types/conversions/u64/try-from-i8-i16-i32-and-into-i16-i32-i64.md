# `u64`: fallible `TryFrom` conversions from the signed types `i8` through `i32` and into the signed types `i16` through `i64`

## `TryFrom<u64>` for `i16`

```rust
impl TryFrom<u64> for i16 {
    fn try_from(u: u64) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `i16::MAX`](../u128/try-into-i8-i16-i32-i64-i128.md#tryfromu128-for-i16).

## `TryFrom<u64>` for `i32`

```rust
impl TryFrom<u64> for i32 {
    fn try_from(u: u64) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `i32::MAX`](../u128/try-into-i8-i16-i32-i64-i128.md#tryfromu128-for-i32).

## `TryFrom<u64>` for `i64`

```rust
impl TryFrom<u64> for i64 {
    fn try_from(u: u64) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `i64::MAX`](../u128/try-into-i8-i16-i32-i64-i128.md#tryfromu128-for-i64).

## `TryFrom<i8>` for `u64`

```rust
impl TryFrom<i8> for u64 {
    fn try_from(u: i8) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is less than `u64::MIN`](../i8/try-from-u128-and-into-u8-u16-u32-u64.md#tryfromi8-for-u64).

## `TryFrom<i16>` for `u64`

```rust
impl TryFrom<i16> for u64 {
    fn try_from(u: i16) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is less than `u64::MIN`](../i8/try-from-u128-and-into-u8-u16-u32-u64.md#tryfromi8-for-u64).

## `TryFrom<i32>` for `u64`

```rust
impl TryFrom<i32> for u64 {
    fn try_from(u: i32) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is less than `u64::MIN`](../i8/try-from-u128-and-into-u8-u16-u32-u64.md#tryfromi8-for-u64).

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L492).
