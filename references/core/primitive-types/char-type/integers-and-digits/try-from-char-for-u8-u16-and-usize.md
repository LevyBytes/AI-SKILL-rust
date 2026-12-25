# `char`: `TryFrom<char>` for `u8`, `u16` and `usize`

## `TryFrom<char>` for `u8`

```rust
impl TryFrom<char> for u8 {
    fn try_from(c: char) -> Result<u8, Self::Error>;
}
```

Stable since 1.59.0; const is nightly-only: `const_convert`.

Maps a `char` with a code point from U+0000 to U+00FF (inclusive) to a byte in `0x00..=0xFF` with
the same value, failing if the code point is greater than U+00FF.

See [`impl From<u8> for char`](../char-type.md) for details on the encoding.

### `try_from`

Tries to convert a [`char`](../char-type.md) into a [`u8`](../../integer-types/unsigned-types.md).

#### Examples

```rust
let a = 'ÿ'; // U+00FF
let b = 'Ā'; // U+0100

assert_eq!(u8::try_from(a), Ok(0xFF_u8));
assert!(u8::try_from(b).is_err());
```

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

Tries to convert a [`char`](../char-type.md) into a [`u16`](../../integer-types/unsigned-types.md).

#### Examples

```rust
let trans_rights = '⚧'; // U+26A7
let ninjas = '🥷'; // U+1F977

assert_eq!(u16::try_from(trans_rights), Ok(0x26A7_u16));
assert!(u16::try_from(ninjas).is_err());
```

## `TryFrom<char>` for `usize`

```rust
impl TryFrom<char> for usize {
    fn try_from(c: char) -> Result<usize, Self::Error>;
}
```

Stable since 1.94.0; const is nightly-only: `const_convert`.

Maps a `char` with a code point from U+0000 to U+10FFFF (inclusive) to a `usize` in
`0x0000..=0x10FFFF` with the same value, failing if the final value is unrepresentable by
`usize`.

Generally speaking, this conversion can be seen as obtaining the character's corresponding
UTF-32 code point to the extent representable by pointer addresses.

### `try_from`

Tries to convert a [`char`](../char-type.md) into a [`usize`](../../integer-types/unsigned-types.md).

#### Examples

```rust
let a = '\u{FFFF}'; // Always succeeds.
let b = '\u{10FFFF}'; // Conditionally succeeds.

assert_eq!(usize::try_from(a), Ok(0xFFFF));

if size_of::<usize>() >= size_of::<u32>() {
    assert_eq!(usize::try_from(b), Ok(0x10FFFF));
} else {
    assert!(matches!(usize::try_from(b), Err(_)));
}
```

Source: [`convert.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/convert.rs#L105).
