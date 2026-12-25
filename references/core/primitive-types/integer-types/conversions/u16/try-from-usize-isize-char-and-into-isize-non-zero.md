# `u16`: fallible `TryFrom` conversions from `usize`, `isize` and `char` and into `isize` and `NonZero<u16>`

## `TryFrom<usize>` for `u16`

```rust
impl TryFrom<usize> for u16 {
    fn try_from(u: usize) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is greater than `u16::MAX`](../u128/try-into-bool-u8-u16-u32-u64.md#tryfromu128-for-u16).

## `TryFrom<isize>` for `u16`

```rust
impl TryFrom<isize> for u16 {
    fn try_from(u: isize) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

[Error when the value is outside the range of the target type](../i8/try-from-i128-u8-u16-u32-u64.md#tryfromi128-for-i8).

## `TryFrom<u16>` for `isize`

```rust
impl TryFrom<u16> for isize {
    fn try_from(value: u16) -> Result<Self, Self::Error>;
}
```

Stable since 1.34.0; const is nightly-only: `const_convert`.

Tries to create the target number type from a source
number type. This never returns an error.

## `TryFrom<u16>` for `NonZero<u16>`

```rust
impl TryFrom<u16> for NonZero<u16> {
    fn try_from(value: u16) -> Result<Self, Self::Error>;
}
```

Stable since 1.46.0; const is nightly-only: `const_convert`.

Attempts to convert [`u16`](../../unsigned-types.md) 
to [`NonZero<u16>`](../../../../num/non-zero-struct/non-zero-struct.md).

## `TryFrom<char>` for `u16`

```rust
impl TryFrom<char> for u16 {
    fn try_from(c: char) -> Result<u16, Self::Error>;
}
```

Stable since 1.74.0; const is nightly-only: `const_convert`.

Maps a `char` with a code point from U+0000 to U+FFFF (inclusive) to a `u16` in `0x0000..=0xFFFF`
with the same value, failing if the code point is greater than U+FFFF.

This corresponds to the UCS-2 encoding, as specified in ISO/IEC 10646:2003.

### `try_from`

Tries to convert a [`char`](../../../char-type/char-type.md) into a [`u16`](../../unsigned-types.md).

#### Examples

```rust
let trans_rights = '⚧'; // U+26A7
let ninjas = '🥷'; // U+1F977

assert_eq!(u16::try_from(trans_rights), Ok(0x26A7_u16));
assert!(u16::try_from(ninjas).is_err());
```

Source: [`num.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/convert/num.rs#L561), [`convert.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/convert.rs).
