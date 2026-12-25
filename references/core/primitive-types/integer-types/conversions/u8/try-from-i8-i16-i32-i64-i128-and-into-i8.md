# `u8`: fallible `TryFrom` conversions from the signed types `i8` through `i128` and into `i8`

## `TryFrom<u8>` for `i8`

```rust
impl TryFrom<u8> for i8 {
    fn try_from(u: u8) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `i8::MAX`](../i8/try-from-i128-u8-u16-u32-u64.md#tryfromu8-for-i8).

## `TryFrom<i8>` for `u8`

```rust
impl TryFrom<i8> for u8 {
    fn try_from(u: i8) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This returns an error if the source value
is less than [`u8::MIN`](../../min.md#min).

## `TryFrom<i16>` for `u8`

```rust
impl TryFrom<i16> for u8 {
    fn try_from(u: i16) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is outside the range of the target type](../i8/try-from-i128-u8-u16-u32-u64.md#tryfromi128-for-i8).

## `TryFrom<i32>` for `u8`

```rust
impl TryFrom<i32> for u8 {
    fn try_from(u: i32) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is outside the range of the target type](../i8/try-from-i128-u8-u16-u32-u64.md#tryfromi128-for-i8).

## `TryFrom<i64>` for `u8`

```rust
impl TryFrom<i64> for u8 {
    fn try_from(u: i64) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is outside the range of the target type](../i8/try-from-i128-u8-u16-u32-u64.md#tryfromi128-for-i8).

## `TryFrom<i128>` for `u8`

```rust
impl TryFrom<i128> for u8 {
    fn try_from(u: i128) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is outside the range of the target type](../i8/try-from-i128-u8-u16-u32-u64.md#tryfromi128-for-i8).

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L489).
