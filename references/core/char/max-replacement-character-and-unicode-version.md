# `std::char`: deprecated constants `MAX`, `REPLACEMENT_CHARACTER` and `UNICODE_VERSION`

## `MAX`

```rust
pub const MAX: char = char::MAX; // '\u{10ffff}'
```

`std::char::MAX`, also `core::char::MAX`. Stable since 1.0.0. Deprecated since TBD: replaced by the `MAX` associated constant on `char`.

The highest valid code point a `char` can have, `'\u{10FFFF}'`. Use [`char::MAX`](../primitive-types/char-type/min-and-max.md#max) instead.

## `REPLACEMENT_CHARACTER`

```rust
pub const REPLACEMENT_CHARACTER: char = char::REPLACEMENT_CHARACTER; // '�'
```

`std::char::REPLACEMENT_CHARACTER`, also `core::char::REPLACEMENT_CHARACTER`. Stable since 1.9.0. Deprecated since TBD: replaced by the `REPLACEMENT_CHARACTER` associated constant on `char`.

`U+FFFD REPLACEMENT CHARACTER` (�) is used in Unicode to represent a
decoding error. Use [`char::REPLACEMENT_CHARACTER`](../primitive-types/char-type/utf8-and-utf16/replacement-character.md) instead.

## `UNICODE_VERSION`

```rust
pub const UNICODE_VERSION: (u8, u8, u8) = char::UNICODE_VERSION;
```

`std::char::UNICODE_VERSION`, also `core::char::UNICODE_VERSION`. Stable since 1.45.0. Deprecated since TBD: replaced by the `UNICODE_VERSION` associated constant on `char`.

The version of [Unicode](https://www.unicode.org/) that the Unicode parts of
`char` and `str` methods are based on. Use [`char::UNICODE_VERSION`](../primitive-types/char-type/unicode-properties/unicode-version.md) instead.

Source: [`char`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/mod.rs#L97).
