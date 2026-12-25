# `bool`: `TryFrom<u8>`, `TryFrom<i128>`, `TryFrom<i64>` and `TryFrom<i32>`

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

## `TryFrom<i128>` for `bool`

```rust
impl TryFrom<i128> for bool {
    fn try_from(i: i128) -> Result<Self, Self::Error>;
}
```

Stable since 1.95.0; const is nightly-only: `const_convert`.

Tries to create a bool from an integer type.
Returns an error if the integer is not 0 or 1.

### Examples

```rust
assert_eq!(bool::try_from(0_i128), Ok(false));

assert_eq!(bool::try_from(1_i128), Ok(true));

assert!(bool::try_from(2_i128).is_err());
```

## `TryFrom<i64>` for `bool`

```rust
impl TryFrom<i64> for bool {
    fn try_from(i: i64) -> Result<Self, Self::Error>;
}
```

Stable since 1.95.0; const is nightly-only: `const_convert`.

Tries to create a bool from an integer type.
Returns an error if the integer is not 0 or 1.

### Examples

```rust
assert_eq!(bool::try_from(0_i64), Ok(false));

assert_eq!(bool::try_from(1_i64), Ok(true));

assert!(bool::try_from(2_i64).is_err());
```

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

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L473).
