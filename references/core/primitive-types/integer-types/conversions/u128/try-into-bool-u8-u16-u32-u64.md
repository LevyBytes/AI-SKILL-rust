# `u128`: fallible `TryFrom` conversions into `bool` and the unsigned types `u8` through `u64`

## `TryFrom<u128>` for `bool`

```rust
impl TryFrom<u128> for bool {
    fn try_from(i: u128) -> Result<Self, Self::Error>;
}
```

Stable since 1.95.0; const is nightly-only: `const_convert`.

Tries to create a bool from an integer type.
Returns an error if the integer is not 0 or 1.

### Examples

```rust
assert_eq!(bool::try_from(0_u128), Ok(false));

assert_eq!(bool::try_from(1_u128), Ok(true));

assert!(bool::try_from(2_u128).is_err());
```

## `TryFrom<u128>` for `u8`

```rust
impl TryFrom<u128> for u8 {
    fn try_from(u: u128) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This returns an error if the source value
is greater than [`u8::MAX`](../../max.md#max).

## `TryFrom<u128>` for `u16`

```rust
impl TryFrom<u128> for u16 {
    fn try_from(u: u128) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This returns an error if the source value
is greater than [`u16::MAX`](../../max.md#max).

## `TryFrom<u128>` for `u32`

```rust
impl TryFrom<u128> for u32 {
    fn try_from(u: u128) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This returns an error if the source value
is greater than [`u32::MAX`](../../max.md#max).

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

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L473).
