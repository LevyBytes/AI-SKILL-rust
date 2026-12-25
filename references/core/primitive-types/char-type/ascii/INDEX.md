# `char`: ASCII tests and case changes

- Open when testing whether a character is below 128, or converting it to `ascii::Char`. [`char`: `is_ascii`, `as_ascii` and `as_ascii_unchecked`](is-ascii-as-ascii-and-as-ascii-unchecked.md).
- Open when getting a copy of a character with only the letters A to Z changed. [`char`: `to_ascii_uppercase` and `to_ascii_lowercase`](to-ascii-uppercase-and-to-ascii-lowercase.md).
- Open when comparing two characters without regard to the case of the letters A to Z. [`char`: `eq_ignore_ascii_case`](eq-ignore-ascii-case.md).
- Open when changing the case of a character variable in place. [`char`: `make_ascii_uppercase` and `make_ascii_lowercase`](make-ascii-uppercase-and-make-ascii-lowercase.md).
- Open when accepting only the letters A to Z in either case, or those letters and the digits 0 to 9. [`char`: `is_ascii_alphabetic` and `is_ascii_alphanumeric`](is-ascii-alphabetic-and-is-ascii-alphanumeric.md).
- Open when testing for the ranges 'A' to 'Z' or 'a' to 'z' only. [`char`: `is_ascii_uppercase` and `is_ascii_lowercase`](is-ascii-uppercase-and-is-ascii-lowercase.md).
- Open when accepting only the decimal digits 0 to 9. [`char`: `is_ascii_digit`](is-ascii-digit.md).
- Open when checking the characters of a base 8 or base 16 number or escape sequence. [`char`: `is_ascii_octdigit` and `is_ascii_hexdigit`](is-ascii-octdigit-and-is-ascii-hexdigit.md).
- Open when testing for punctuation and symbols such as `!`, `/`, `@` or `~`. [`char`: `is_ascii_punctuation`](is-ascii-punctuation.md).
- Open when testing for visible characters from `!` to `~`, without the space. [`char`: `is_ascii_graphic`](is-ascii-graphic.md).
- Open when testing for space, tab, line feed, form feed or carriage return, or asking which standards define whitespace differently. [`char`: `is_ascii_whitespace`](is-ascii-whitespace.md).
- Open when testing for the control characters U+0000 to U+001F and U+007F. [`char`: `is_ascii_control`](is-ascii-control.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
