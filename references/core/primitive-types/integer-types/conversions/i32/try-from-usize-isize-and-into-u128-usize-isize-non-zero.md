# `i32`: fallible `TryFrom` conversions from `usize` and `isize` and into `u128`, `usize`, `isize` and `NonZero<i32>`

## `TryFrom<i32>` for `u128`

```rust
impl TryFrom<i32> for u128 {
    fn try_from(u: i32) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is less than `u128::MIN`](../u128/try-from-i8-i16-i32-i64-i128.md#tryfromi8-for-u128).

## `TryFrom<usize>` for `i32`

```rust
impl TryFrom<usize> for i32 {
    fn try_from(u: usize) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `i32::MAX`](../u128/try-into-i8-i16-i32-i64-i128.md#tryfromu128-for-i32).

## `TryFrom<isize>` for `i32`

```rust
impl TryFrom<isize> for i32 {
    fn try_from(u: isize) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is outside the range of the target type](../i8/try-from-i128-u8-u16-u32-u64.md#tryfromi128-for-i8).

## `TryFrom<i32>` for `usize`

```rust
impl TryFrom<i32> for usize {
    fn try_from(u: i32) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is less than `usize::MIN`](../usize/try-from-u32-u64-u128-i8-i16-i32.md#tryfromi8-for-usize).

## `TryFrom<i32>` for `isize`

```rust
impl TryFrom<i32> for isize {
    fn try_from(value: i32) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This never returns an error.

## `TryFrom<i32>` for `NonZero<i32>`

```rust
impl TryFrom<i32> for NonZero<i32> {
    fn try_from(value: i32) -> Result<Self, Self::Error>;
}
```

Stable since 1.46.0; const is nightly-only: `const_convert`.

Attempts to convert [`i32`](../../signed-types.md) 
to [`NonZero<i32>`](../../../../num/non-zero-struct/non-zero-struct.md).

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L500).
