# `bool`: `TryFrom<i16>` and `TryFrom<i8>`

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

## `TryFrom<i8>` for `bool`

```rust
impl TryFrom<i8> for bool {
    fn try_from(i: i8) -> Result<Self, Self::Error>;
}
```

Stable since 1.95.0; const is nightly-only: `const_convert`.

Tries to create a bool from an integer type.
Returns an error if the integer is not 0 or 1.

### Examples

```rust
assert_eq!(bool::try_from(0_i8), Ok(false));

assert_eq!(bool::try_from(1_i8), Ok(true));

assert!(bool::try_from(2_i8).is_err());
```

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L474).
