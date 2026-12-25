# `i8`: fallible `TryFrom` conversions from `u128` and into the unsigned types `u8` through `u64`

## `TryFrom<u128>` for `i8`

```rust
impl TryFrom<u128> for i8 {
    fn try_from(u: u128) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `i8::MAX`](try-from-i128-u8-u16-u32-u64.md#tryfromu8-for-i8).

## `TryFrom<i8>` for `u8`

```rust
impl TryFrom<i8> for u8 {
    fn try_from(u: i8) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This returns an error if the source value
is less than [`u8::MIN`](../../min.md#min).

## `TryFrom<i8>` for `u16`

```rust
impl TryFrom<i8> for u16 {
    fn try_from(u: i8) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This returns an error if the source value
is less than [`u16::MIN`](../../min.md#min).

## `TryFrom<i8>` for `u32`

```rust
impl TryFrom<i8> for u32 {
    fn try_from(u: i8) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This returns an error if the source value
is less than [`u32::MIN`](../../min.md#min).

## `TryFrom<i8>` for `u64`

```rust
impl TryFrom<i8> for u64 {
    fn try_from(u: i8) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This returns an error if the source value
is less than [`u64::MIN`](../../min.md#min).

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L493).
