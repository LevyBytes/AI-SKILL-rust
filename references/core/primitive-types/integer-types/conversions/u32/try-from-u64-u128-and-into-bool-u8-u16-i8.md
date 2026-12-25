# `u32`: fallible `TryFrom` conversions from `u64` and `u128` and into `bool`, `u8`, `u16` and `i8`

## `TryFrom<u32>` for `bool`

```rust
impl TryFrom<u32> for bool {
    fn try_from(i: u32) -> Result<Self, Self::Error>;
}
```

Stable since 1.95.0; const is nightly-only: `const_convert`.

Tries to create a bool from an integer type.
Returns an error if the integer is not 0 or 1.

### Examples

```rust
assert_eq!(bool::try_from(0_u32), Ok(false));

assert_eq!(bool::try_from(1_u32), Ok(true));

assert!(bool::try_from(2_u32).is_err());
```

## `TryFrom<u32>` for `u8`

```rust
impl TryFrom<u32> for u8 {
    fn try_from(u: u32) -> Result<Self, Self::Error>;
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

## `TryFrom<u64>` for `u32`

```rust
impl TryFrom<u64> for u32 {
    fn try_from(u: u64) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `u32::MAX`](../u128/try-into-bool-u8-u16-u32-u64.md#tryfromu128-for-u32).

## `TryFrom<u128>` for `u32`

```rust
impl TryFrom<u128> for u32 {
    fn try_from(u: u128) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `u32::MAX`](../u128/try-into-bool-u8-u16-u32-u64.md#tryfromu128-for-u32).

## `TryFrom<u32>` for `i8`

```rust
impl TryFrom<u32> for i8 {
    fn try_from(u: u32) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `i8::MAX`](../i8/try-from-i128-u8-u16-u32-u64.md#tryfromu8-for-i8).

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L473).
