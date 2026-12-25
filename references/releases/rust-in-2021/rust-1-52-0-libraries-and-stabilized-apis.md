# Rust 1.52.0 (2021-05-06): Libraries and Stabilised APIs

## Libraries

- [`OsString` now implements `Extend` and `FromIterator`.](https://github.com/rust-lang/rust/pull/82121)
- [`cmp::Reverse` now has `#[repr(transparent)]` representation.](https://github.com/rust-lang/rust/pull/81879)
- [`Arc<impl Error>` now implements `error::Error`.](https://github.com/rust-lang/rust/pull/80553)
- [All integer division and remainder operations are now `const`.](https://github.com/rust-lang/rust/pull/80962)

## Stabilised APIs

- [`Arguments::as_str`](../../core/fmt/arguments-struct/as-str.md)
- [`char::MAX`](../../core/primitive-types/char-type/min-and-max.md#max)
- [`char::REPLACEMENT_CHARACTER`](../../core/primitive-types/char-type/utf8-and-utf16/replacement-character.md)
- [`char::UNICODE_VERSION`](../../core/primitive-types/char-type/unicode-properties/unicode-version.md)
- [`char::decode_utf16`](../../core/primitive-types/char-type/utf8-and-utf16/decode-utf16.md)
- [`char::from_digit`](../../core/primitive-types/char-type/integers-and-digits/from-digit.md)
- [`char::from_u32_unchecked`](../../core/primitive-types/char-type/integers-and-digits/from-u32-and-from-u32-unchecked.md#from_u32_unchecked)
- [`char::from_u32`](../../core/primitive-types/char-type/integers-and-digits/from-u32-and-from-u32-unchecked.md#from_u32)
- [`slice::partition_point`](../../core/primitive-types/slice-type/searching/partition-point.md)
- [`str::rsplit_once`](../../core/primitive-types/str-type/splitting/split-once-and-rsplit-once.md#rsplit_once)
- [`str::split_once`](../../core/primitive-types/str-type/splitting/split-once-and-rsplit-once.md#split_once)

The following previously stable APIs are now `const`.

- [`char::len_utf8`](../../core/primitive-types/char-type/utf8-and-utf16/len-utf8-and-len-utf16.md#len_utf8)
- [`char::len_utf16`](../../core/primitive-types/char-type/utf8-and-utf16/len-utf8-and-len-utf16.md#len_utf16)
- [`char::to_ascii_uppercase`](../../core/primitive-types/char-type/ascii/to-ascii-uppercase-and-to-ascii-lowercase.md#to_ascii_uppercase)
- [`char::to_ascii_lowercase`](../../core/primitive-types/char-type/ascii/to-ascii-uppercase-and-to-ascii-lowercase.md#to_ascii_lowercase)
- [`char::eq_ignore_ascii_case`](../../core/primitive-types/char-type/ascii/eq-ignore-ascii-case.md)
- [`u8::to_ascii_uppercase`](../../core/primitive-types/integer-types/ascii/to-ascii-uppercase-and-to-ascii-lowercase.md#to_ascii_uppercase)
- [`u8::to_ascii_lowercase`](../../core/primitive-types/integer-types/ascii/to-ascii-uppercase-and-to-ascii-lowercase.md#to_ascii_lowercase)
- [`u8::eq_ignore_ascii_case`](../../core/primitive-types/integer-types/ascii/eq-ignore-ascii-case.md)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
