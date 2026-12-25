# `isize`: fallible `TryFrom` conversions from the unsigned types `u32` through `u128` and the signed types `i32` through `i128` and into `NonZero<isize>`

## `TryFrom<u32>` for `isize`

```rust
impl TryFrom<u32> for isize {
    fn try_from(value: u32) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This never returns an error.

## `TryFrom<u64>` for `isize`

```rust
impl TryFrom<u64> for isize {
    fn try_from(u: u64) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `isize::MAX`](try-from-usize-and-into-usize-u8-u16-u32-u64.md#tryfromusize-for-isize).

## `TryFrom<u128>` for `isize`

```rust
impl TryFrom<u128> for isize {
    fn try_from(u: u128) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `isize::MAX`](try-from-usize-and-into-usize-u8-u16-u32-u64.md#tryfromusize-for-isize).

## `TryFrom<i32>` for `isize`

```rust
impl TryFrom<i32> for isize {
    fn try_from(value: i32) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This never returns an error.

## `TryFrom<i64>` for `isize`

```rust
impl TryFrom<i64> for isize {
    fn try_from(value: i64) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This never returns an error.

## `TryFrom<i128>` for `isize`

```rust
impl TryFrom<i128> for isize {
    fn try_from(u: i128) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is outside the range of the target type](../i8/try-from-i128-u8-u16-u32-u64.md#tryfromi128-for-i8).

## `TryFrom<isize>` for `NonZero<isize>`

```rust
impl TryFrom<isize> for NonZero<isize> {
    fn try_from(value: isize) -> Result<Self, Self::Error>;
}
```

Stable since 1.46.0; const is nightly-only: `const_convert`.

Attempts to convert [`isize`](../../signed-types.md) 
to [`NonZero<isize>`](../../../../num/non-zero-struct/non-zero-struct.md).

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L576).
