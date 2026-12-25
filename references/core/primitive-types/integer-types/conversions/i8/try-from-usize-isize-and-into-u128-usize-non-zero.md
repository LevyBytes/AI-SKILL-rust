# `i8`: fallible `TryFrom` conversions from `usize` and `isize` and into `u128`, `usize` and `NonZero<i8>`

## `TryFrom<i8>` for `u128`

```rust
impl TryFrom<i8> for u128 {
    fn try_from(u: i8) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is less than `u128::MIN`](../u128/try-from-i8-i16-i32-i64-i128.md#tryfromi8-for-u128).

## `TryFrom<usize>` for `i8`

```rust
impl TryFrom<usize> for i8 {
    fn try_from(u: usize) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `i8::MAX`](try-from-i128-u8-u16-u32-u64.md#tryfromu8-for-i8).

## `TryFrom<isize>` for `i8`

```rust
impl TryFrom<isize> for i8 {
    fn try_from(u: isize) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is outside the range of the target type](try-from-i128-u8-u16-u32-u64.md#tryfromi128-for-i8).

## `TryFrom<i8>` for `usize`

```rust
impl TryFrom<i8> for usize {
    fn try_from(u: i8) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is less than `usize::MIN`](../usize/try-from-u32-u64-u128-i8-i16-i32.md#tryfromi8-for-usize).

## `TryFrom<i8>` for `NonZero<i8>`

```rust
impl TryFrom<i8> for NonZero<i8> {
    fn try_from(value: i8) -> Result<Self, Self::Error>;
}
```

Stable since 1.46.0; const is nightly-only: `const_convert`.

Attempts to convert [`i8`](../../signed-types.md) 
to [`NonZero<i8>`](../../../../num/non-zero-struct/non-zero-struct.md).

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L496).
