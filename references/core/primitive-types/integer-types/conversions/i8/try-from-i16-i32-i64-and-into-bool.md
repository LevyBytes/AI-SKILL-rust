# `i8`: fallible `TryFrom` conversions from the signed types `i16` through `i64` and into `bool`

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

## `TryFrom<i16>` for `i8`

```rust
impl TryFrom<i16> for i8 {
    fn try_from(u: i16) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is outside the range of the target type](try-from-i128-u8-u16-u32-u64.md#tryfromi128-for-i8).

## `TryFrom<i32>` for `i8`

```rust
impl TryFrom<i32> for i8 {
    fn try_from(u: i32) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is outside the range of the target type](try-from-i128-u8-u16-u32-u64.md#tryfromi128-for-i8).

## `TryFrom<i64>` for `i8`

```rust
impl TryFrom<i64> for i8 {
    fn try_from(u: i64) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is outside the range of the target type](try-from-i128-u8-u16-u32-u64.md#tryfromi128-for-i8).

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L474).
