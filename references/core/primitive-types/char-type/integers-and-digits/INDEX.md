# `char`: conversion from and to integers and digits

- Open when building a character from a code point that may be a surrogate or too large. [`char`: `from_u32` and `from_u32_unchecked`](from-u32-and-from-u32-unchecked.md).
- Open when printing a number from 0 to 35 as one character in a base such as 10 or 16. [`char`: `from_digit`](from-digit.md).
- Open when checking input characters against a chosen base, where only ASCII digits and letters count. [`char`: `is_digit`](is-digit.md).
- Open when a parser needs the numeric value of a character in a chosen base. [`char`: `to_digit`](to-digit.md).
- Open when getting the code point of a character as a number. [`char`: `to_u32`](to-u32.md).
- Open when converting a character to its code point in an integer that always holds it. [`char`: `From<char>` for `u32`, `u64` and `u128`](from-char-for-u32-u64-and-u128.md).
- Open when turning a byte into a character, or asking which encoding such as ISO-8859-1 or Windows-1252 this decodes. [`char`: `From<u8>`](from-u8-for-char.md).
- Open when converting a character to an integer that may be too small for its code point. [`char`: `TryFrom<char>` for `u8`, `u16` and `usize`](try-from-char-for-u8-u16-and-usize.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
