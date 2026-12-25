# `u64`: fallible `TryFrom` conversions from `u128` and into `bool`, the unsigned types `u8` through `u32` and `i8`

## `TryFrom<u64>` for `bool`

```rust
impl TryFrom<u64> for bool {
    fn try_from(i: u64) -> Result<Self, Self::Error>;
}
```

Stable since 1.95.0; const is nightly-only: `const_convert`.

Tries to create a bool from an integer type.
Returns an error if the integer is not 0 or 1.

### Examples

```rust
assert_eq!(bool::try_from(0_u64), Ok(false));

assert_eq!(bool::try_from(1_u64), Ok(true));

assert!(bool::try_from(2_u64).is_err());
```

## `TryFrom<u64>` for `u8`

```rust
impl TryFrom<u64> for u8 {
    fn try_from(u: u64) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `u8::MAX`](../u128/try-into-bool-u8-u16-u32-u64.md#tryfromu128-for-u8).

## `TryFrom<u64>` for `u16`

```rust
impl TryFrom<u64> for u16 {
    fn try_from(u: u64) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `u16::MAX`](../u128/try-into-bool-u8-u16-u32-u64.md#tryfromu128-for-u16).

## `TryFrom<u64>` for `u32`

```rust
impl TryFrom<u64> for u32 {
    fn try_from(u: u64) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `u32::MAX`](../u128/try-into-bool-u8-u16-u32-u64.md#tryfromu128-for-u32).

## `TryFrom<u128>` for `u64`

```rust
impl TryFrom<u128> for u64 {
    fn try_from(u: u128) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This returns an error if the source value
is greater than [`u64::MAX`](../../max.md#max).

## `TryFrom<u64>` for `i8`

```rust
impl TryFrom<u64> for i8 {
    fn try_from(u: u64) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `i8::MAX`](../i8/try-from-i128-u8-u16-u32-u64.md#tryfromu8-for-i8).

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L473).
