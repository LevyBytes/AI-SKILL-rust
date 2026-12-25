# `u32`: fallible `TryFrom` conversions from `i128`, `usize` and `isize` and into `usize`, `isize` and `NonZero<u32>`

## `TryFrom<i128>` for `u32`

```rust
impl TryFrom<i128> for u32 {
    fn try_from(u: i128) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is outside the range of the target type](../i8/try-from-i128-u8-u16-u32-u64.md#tryfromi128-for-i8).

## `TryFrom<usize>` for `u32`

```rust
impl TryFrom<usize> for u32 {
    fn try_from(u: usize) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `u32::MAX`](../u128/try-into-bool-u8-u16-u32-u64.md#tryfromu128-for-u32).

## `TryFrom<isize>` for `u32`

```rust
impl TryFrom<isize> for u32 {
    fn try_from(u: isize) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is outside the range of the target type](../i8/try-from-i128-u8-u16-u32-u64.md#tryfromi128-for-i8).

## `TryFrom<u32>` for `usize`

```rust
impl TryFrom<u32> for usize {
    fn try_from(value: u32) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This never returns an error.

## `TryFrom<u32>` for `isize`

```rust
impl TryFrom<u32> for isize {
    fn try_from(value: u32) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This never returns an error.

## `TryFrom<u32>` for `NonZero<u32>`

```rust
impl TryFrom<u32> for NonZero<u32> {
    fn try_from(value: u32) -> Result<Self, Self::Error>;
}
```

Stable since 1.46.0; const is nightly-only: `const_convert`.

Attempts to convert [`u32`](../../unsigned-types.md) 
to [`NonZero<u32>`](../../../../num/non-zero-struct/non-zero-struct.md).

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L503).
