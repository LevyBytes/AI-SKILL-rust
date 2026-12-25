# `char`: `From<u8>`

```rust
impl From<u8> for char {
    fn from(i: u8) -> Self;
}
```

Stable since 1.13.0; const is nightly-only: `const_convert`.

Maps a byte in `0x00..=0xFF` to a `char` whose code point has the same value from U+0000 to U+00FF
(inclusive).

Unicode is designed such that this effectively decodes bytes
with the character encoding that IANA calls ISO-8859-1.
This encoding is compatible with ASCII.

Note that this is different from ISO/IEC 8859-1 a.k.a. ISO 8859-1 (with one less hyphen),
which leaves some "blanks", byte values that are not assigned to any character.
ISO-8859-1 (the IANA one) assigns them to the C0 and C1 control codes.

Note that this is *also* different from Windows-1252 a.k.a. code page 1252,
which is a superset ISO/IEC 8859-1 that assigns some (not all!) blanks
to punctuation and various Latin characters.

To confuse things further, [on the Web](https://encoding.spec.whatwg.org/)
`ascii`, `iso-8859-1`, and `windows-1252` are all aliases
for a superset of Windows-1252 that fills the remaining blanks with corresponding
C0 and C1 control codes.

## `from`

Converts a [`u8`](../../integer-types/unsigned-types.md) into a [`char`](../char-type.md).

### Examples

```rust
let u = 32 as u8;
let c = char::from(u);

assert!(4 == size_of_val(&c))
```

Source: [`convert.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/convert.rs#L217).
