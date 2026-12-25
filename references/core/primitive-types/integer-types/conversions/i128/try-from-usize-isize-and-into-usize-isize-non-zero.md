# `i128`: fallible `TryFrom` conversions from `usize` and `isize` and into `usize`, `isize` and `NonZero<i128>`

## `TryFrom<usize>` for `i128`

```rust
impl TryFrom<usize> for i128 {
    fn try_from(value: usize) -> Result<Self, Self::Error>;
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

## `TryFrom<i128>` for `usize`

```rust
impl TryFrom<i128> for usize {
    fn try_from(u: i128) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is outside the range of the target type](../i8/try-from-i128-u8-u16-u32-u64.md#tryfromi128-for-i8).

## `TryFrom<i128>` for `isize`

```rust
impl TryFrom<i128> for isize {
    fn try_from(u: i128) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is outside the range of the target type](../i8/try-from-i128-u8-u16-u32-u64.md#tryfromi128-for-i8).

## `TryFrom<i128>` for `NonZero<i128>`

```rust
impl TryFrom<i128> for NonZero<i128> {
    fn try_from(value: i128) -> Result<Self, Self::Error>;
}
```

Stable since 1.46.0; const is nightly-only: `const_convert`.

Attempts to convert [`i128`](../../c-abi-compatibility.md) 
to [`NonZero<i128>`](../../../../num/non-zero-struct/non-zero-struct.md).

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L564).
