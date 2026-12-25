# `u64`: fallible `TryFrom` conversions from `i64`, `i128`, `usize` and `isize` and into `usize`, `isize` and `NonZero<u64>`

## `TryFrom<i64>` for `u64`

```rust
impl TryFrom<i64> for u64 {
    fn try_from(u: i64) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is less than `u64::MIN`](../i8/try-from-u128-and-into-u8-u16-u32-u64.md#tryfromi8-for-u64).

## `TryFrom<i128>` for `u64`

```rust
impl TryFrom<i128> for u64 {
    fn try_from(u: i128) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is outside the range of the target type](../i8/try-from-i128-u8-u16-u32-u64.md#tryfromi128-for-i8).

## `TryFrom<usize>` for `u64`

```rust
impl TryFrom<usize> for u64 {
    fn try_from(value: usize) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This never returns an error.

## `TryFrom<isize>` for `u64`

```rust
impl TryFrom<isize> for u64 {
    fn try_from(u: isize) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is less than `u64::MIN`](../i8/try-from-u128-and-into-u8-u16-u32-u64.md#tryfromi8-for-u64).

## `TryFrom<u64>` for `usize`

```rust
impl TryFrom<u64> for usize {
    fn try_from(value: u64) -> Result<Self, Self::Error>;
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

[Error when the value is greater than `isize::MAX`](../isize/try-from-usize-and-into-usize-u8-u16-u32-u64.md#tryfromusize-for-isize).

## `TryFrom<u64>` for `NonZero<u64>`

```rust
impl TryFrom<u64> for NonZero<u64> {
    fn try_from(value: u64) -> Result<Self, Self::Error>;
}
```

Stable since 1.46.0; const is nightly-only: `const_convert`.

Attempts to convert [`u64`](../../unsigned-types.md) 
to [`NonZero<u64>`](../../../../num/non-zero-struct/non-zero-struct.md).

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L502).
