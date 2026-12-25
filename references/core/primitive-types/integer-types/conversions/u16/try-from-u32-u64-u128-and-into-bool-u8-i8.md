# `u16`: fallible `TryFrom` conversions from the unsigned types `u32` through `u128` and into `bool`, `u8` and `i8`

## `TryFrom<u16>` for `bool`

```rust
impl TryFrom<u16> for bool {
    fn try_from(i: u16) -> Result<Self, Self::Error>;
}
```

Stable since 1.95.0; const is nightly-only: `const_convert`.

Tries to create a bool from an integer type.
Returns an error if the integer is not 0 or 1.

### Examples

```rust
assert_eq!(bool::try_from(0_u16), Ok(false));

assert_eq!(bool::try_from(1_u16), Ok(true));

assert!(bool::try_from(2_u16).is_err());
```

## `TryFrom<u16>` for `u8`

```rust
impl TryFrom<u16> for u8 {
    fn try_from(u: u16) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `u8::MAX`](../u128/try-into-bool-u8-u16-u32-u64.md#tryfromu128-for-u8).

## `TryFrom<u32>` for `u16`

```rust
impl TryFrom<u32> for u16 {
    fn try_from(u: u32) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `u16::MAX`](../u128/try-into-bool-u8-u16-u32-u64.md#tryfromu128-for-u16).

## `TryFrom<u64>` for `u16`

```rust
impl TryFrom<u64> for u16 {
    fn try_from(u: u64) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `u16::MAX`](../u128/try-into-bool-u8-u16-u32-u64.md#tryfromu128-for-u16).

## `TryFrom<u128>` for `u16`

```rust
impl TryFrom<u128> for u16 {
    fn try_from(u: u128) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `u16::MAX`](../u128/try-into-bool-u8-u16-u32-u64.md#tryfromu128-for-u16).

## `TryFrom<u16>` for `i8`

```rust
impl TryFrom<u16> for i8 {
    fn try_from(u: u16) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `i8::MAX`](../i8/try-from-i128-u8-u16-u32-u64.md#tryfromu8-for-i8).

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L473).
