# `std::ascii::Char` enum: how the variants are named

## Names

The variants on this type are [Unicode names](https://www.unicode.org/Public/15.0.0/ucd/NamesList.txt) of the characters
in upper camel case, with a few tweaks:

- For `<control>` characters, the primary alias name is used.
- `LATIN` is dropped, as this block has no non-latin letters.
- `LETTER` is dropped, as `CAPITAL`/`SMALL` suffices in this block.
- `DIGIT`s use a single digit rather than writing out `ZERO`, `ONE`, etc.

## Variants

Each variant: nightly-only: `ascii_char_variants`.

Source: [`ascii_char.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ascii/ascii_char.rs#L61).
