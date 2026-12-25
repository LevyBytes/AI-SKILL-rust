# `u128`: fallible `TryFrom` conversions from `usize` and `isize` and into `usize`, `isize` and `NonZero<u128>`

## `TryFrom<usize>` for `u128`

```rust
impl TryFrom<usize> for u128 {
    fn try_from(value: usize) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This never returns an error.

## `TryFrom<isize>` for `u128`

```rust
impl TryFrom<isize> for u128 {
    fn try_from(u: isize) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is less than `u128::MIN`](try-from-i8-i16-i32-i64-i128.md#tryfromi8-for-u128).

## `TryFrom<u128>` for `usize`

```rust
impl TryFrom<u128> for usize {
    fn try_from(u: u128) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This returns an error if the source value
is greater than [`usize::MAX`](../../max.md#max).

## `TryFrom<u128>` for `isize`

```rust
impl TryFrom<u128> for isize {
    fn try_from(u: u128) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `isize::MAX`](../isize/try-from-usize-and-into-usize-u8-u16-u32-u64.md#tryfromusize-for-isize).

## `TryFrom<u128>` for `NonZero<u128>`

```rust
impl TryFrom<u128> for NonZero<u128> {
    fn try_from(value: u128) -> Result<Self, Self::Error>;
}
```

Stable since 1.46.0; const is nightly-only: `const_convert`.

Attempts to convert [`u128`](../../unsigned-types.md) 
to [`NonZero<u128>`](../../../../num/non-zero-struct/non-zero-struct.md).

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L562).
