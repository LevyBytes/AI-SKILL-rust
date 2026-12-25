# `u128`: fallible `TryFrom` conversions from the signed types `i8` through `i128`

## `TryFrom<i8>` for `u128`

```rust
impl TryFrom<i8> for u128 {
    fn try_from(u: i8) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This returns an error if the source value
is less than [`u128::MIN`](../../min.md#min).

## `TryFrom<i16>` for `u128`

```rust
impl TryFrom<i16> for u128 {
    fn try_from(u: i16) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This returns an error if the source value
is less than [`u128::MIN`](../../min.md#min).

## `TryFrom<i32>` for `u128`

```rust
impl TryFrom<i32> for u128 {
    fn try_from(u: i32) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This returns an error if the source value
is less than [`u128::MIN`](../../min.md#min).

## `TryFrom<i64>` for `u128`

```rust
impl TryFrom<i64> for u128 {
    fn try_from(u: i64) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This returns an error if the source value
is less than [`u128::MIN`](../../min.md#min).

## `TryFrom<i128>` for `u128`

```rust
impl TryFrom<i128> for u128 {
    fn try_from(u: i128) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This returns an error if the source value
is less than [`u128::MIN`](../../min.md#min).

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L496).
