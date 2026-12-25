# `u8`: fallible `TryFrom` conversions from the unsigned types `u16` through `u128` and into `bool`

## `TryFrom<u8>` for `bool`

```rust
impl TryFrom<u8> for bool {
    fn try_from(i: u8) -> Result<Self, Self::Error>;
}
```

Stable since 1.95.0; const is nightly-only: `const_convert`.

Tries to create a bool from an integer type.
Returns an error if the integer is not 0 or 1.

### Examples

```rust
assert_eq!(bool::try_from(0_u8), Ok(false));

assert_eq!(bool::try_from(1_u8), Ok(true));

assert!(bool::try_from(2_u8).is_err());
```

## `TryFrom<u16>` for `u8`

```rust
impl TryFrom<u16> for u8 {
    fn try_from(u: u16) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `u8::MAX`](../u128/try-into-bool-u8-u16-u32-u64.md#tryfromu128-for-u8).

## `TryFrom<u32>` for `u8`

```rust
impl TryFrom<u32> for u8 {
    fn try_from(u: u32) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `u8::MAX`](../u128/try-into-bool-u8-u16-u32-u64.md#tryfromu128-for-u8).

## `TryFrom<u64>` for `u8`

```rust
impl TryFrom<u64> for u8 {
    fn try_from(u: u64) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `u8::MAX`](../u128/try-into-bool-u8-u16-u32-u64.md#tryfromu128-for-u8).

## `TryFrom<u128>` for `u8`

```rust
impl TryFrom<u128> for u8 {
    fn try_from(u: u128) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `u8::MAX`](../u128/try-into-bool-u8-u16-u32-u64.md#tryfromu128-for-u8).

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L473).
