# `bool`: `TryFrom<u128>`, `TryFrom<u64>`, `TryFrom<u32>` and `TryFrom<u16>`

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

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L473).
