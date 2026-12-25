# `i16`: fallible `TryFrom` conversions from the signed types `i32` through `i128` and `u16` and into `bool` and `i8`

## `TryFrom<i16>` for `bool`

```rust
impl TryFrom<i16> for bool {
    fn try_from(i: i16) -> Result<Self, Self::Error>;
}
```

Stable since 1.95.0; const is nightly-only: `const_convert`.

Tries to create a bool from an integer type.
Returns an error if the integer is not 0 or 1.

### Examples

```rust
assert_eq!(bool::try_from(0_i16), Ok(false));

assert_eq!(bool::try_from(1_i16), Ok(true));

assert!(bool::try_from(2_i16).is_err());
```

## `TryFrom<i16>` for `i8`

```rust
impl TryFrom<i16> for i8 {
    fn try_from(u: i16) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is outside the range of the target type](../i8/try-from-i128-u8-u16-u32-u64.md#tryfromi128-for-i8).

## `TryFrom<i32>` for `i16`

```rust
impl TryFrom<i32> for i16 {
    fn try_from(u: i32) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is outside the range of the target type](../i8/try-from-i128-u8-u16-u32-u64.md#tryfromi128-for-i8).

## `TryFrom<i64>` for `i16`

```rust
impl TryFrom<i64> for i16 {
    fn try_from(u: i64) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is outside the range of the target type](../i8/try-from-i128-u8-u16-u32-u64.md#tryfromi128-for-i8).

## `TryFrom<i128>` for `i16`

```rust
impl TryFrom<i128> for i16 {
    fn try_from(u: i128) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is outside the range of the target type](../i8/try-from-i128-u8-u16-u32-u64.md#tryfromi128-for-i8).

## `TryFrom<u16>` for `i16`

```rust
impl TryFrom<u16> for i16 {
    fn try_from(u: u16) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `i16::MAX`](../u128/try-into-i8-i16-i32-i64-i128.md#tryfromu128-for-i16).

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L474).
