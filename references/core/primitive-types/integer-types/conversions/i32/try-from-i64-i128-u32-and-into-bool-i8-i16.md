# `i32`: fallible `TryFrom` conversions from `i64`, `i128` and `u32` and into `bool`, `i8` and `i16`

## `TryFrom<i32>` for `bool`

```rust
impl TryFrom<i32> for bool {
    fn try_from(i: i32) -> Result<Self, Self::Error>;
}
```

Stable since 1.95.0; const is nightly-only: `const_convert`.

Tries to create a bool from an integer type.
Returns an error if the integer is not 0 or 1.

### Examples

```rust
assert_eq!(bool::try_from(0_i32), Ok(false));

assert_eq!(bool::try_from(1_i32), Ok(true));

assert!(bool::try_from(2_i32).is_err());
```

## `TryFrom<i32>` for `i8`

```rust
impl TryFrom<i32> for i8 {
    fn try_from(u: i32) -> Result<Self, Self::Error>;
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

## `TryFrom<i64>` for `i32`

```rust
impl TryFrom<i64> for i32 {
    fn try_from(u: i64) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is outside the range of the target type](../i8/try-from-i128-u8-u16-u32-u64.md#tryfromi128-for-i8).

## `TryFrom<i128>` for `i32`

```rust
impl TryFrom<i128> for i32 {
    fn try_from(u: i128) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is outside the range of the target type](../i8/try-from-i128-u8-u16-u32-u64.md#tryfromi128-for-i8).

## `TryFrom<u32>` for `i32`

```rust
impl TryFrom<u32> for i32 {
    fn try_from(u: u32) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `i32::MAX`](../u128/try-into-i8-i16-i32-i64-i128.md#tryfromu128-for-i32).

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L474).
