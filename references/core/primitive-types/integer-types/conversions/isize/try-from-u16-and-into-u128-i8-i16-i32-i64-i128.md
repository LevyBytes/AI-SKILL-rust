# `isize`: fallible `TryFrom` conversions from `u16` and into `u128` and the signed types `i8` through `i128`

## `TryFrom<isize>` for `u128`

```rust
impl TryFrom<isize> for u128 {
    fn try_from(u: isize) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is less than `u128::MIN`](../u128/try-from-i8-i16-i32-i64-i128.md#tryfromi8-for-u128).

## `TryFrom<isize>` for `i8`

```rust
impl TryFrom<isize> for i8 {
    fn try_from(u: isize) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is outside the range of the target type](../i8/try-from-i128-u8-u16-u32-u64.md#tryfromi128-for-i8).

## `TryFrom<isize>` for `i16`

```rust
impl TryFrom<isize> for i16 {
    fn try_from(u: isize) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is outside the range of the target type](../i8/try-from-i128-u8-u16-u32-u64.md#tryfromi128-for-i8).

## `TryFrom<isize>` for `i32`

```rust
impl TryFrom<isize> for i32 {
    fn try_from(u: isize) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is outside the range of the target type](../i8/try-from-i128-u8-u16-u32-u64.md#tryfromi128-for-i8).

## `TryFrom<isize>` for `i64`

```rust
impl TryFrom<isize> for i64 {
    fn try_from(value: isize) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This never returns an error.

## `TryFrom<isize>` for `i128`

```rust
impl TryFrom<isize> for i128 {
    fn try_from(value: isize) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This never returns an error.

## `TryFrom<u16>` for `isize`

```rust
impl TryFrom<u16> for isize {
    fn try_from(value: u16) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This never returns an error.

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L567).
