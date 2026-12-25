# Integer ASCII methods

- Open when `a` and `A` should count as equal. [`u8`: comparison without case with `eq_ignore_ascii_case`](eq-ignore-ascii-case.md).
- Open when a byte should print as itself or as an escape such as `\t`. [`u8`: escaped output with `escape_ascii`](escape-ascii.md).
- Open when `u8` code must check if the value is an ASCII alphabetic character. [`u8`: `is_ascii_alphabetic`](is-ascii-alphabetic.md).
- Open when `u8` code must check if the value is an ASCII alphanumeric character. [`u8`: `is_ascii_alphanumeric`](is-ascii-alphanumeric.md).
- Open when a byte may lie outside the 7-bit range and the code needs a yes or no, an `Option`, or an unchecked character. [`u8`: testing for ASCII and converting to `ascii::Char` with `is_ascii`, `as_ascii` and `as_ascii_unchecked`](is-ascii-as-ascii-and-as-ascii-unchecked.md).
- Open when testing for a NUL, an escape or another control character, or DELETE. [`u8`: `is_ascii_control`](is-ascii-control.md).
- Open when `u8` code must check if the value is an ASCII decimal digit: U+0030 '0' ..= U+0039 '9'. [`u8`: `is_ascii_digit`](is-ascii-digit.md).
- Open when `u8` code must check if the value is an ASCII graphic character (i.e. not whitespace or control). [`u8`: `is_ascii_graphic`](is-ascii-graphic.md).
- Open when `u8` code must check if the value is an ASCII hexadecimal digit. [`u8`: `is_ascii_hexdigit`](is-ascii-hexdigit.md).
- Open when `u8` code must check if the value is an ASCII lowercase character: U+0061 'a' ..= U+007A 'z'. [`u8`: `is_ascii_lowercase`](is-ascii-lowercase.md).
- Open when `u8` code must check if the value is an ASCII octal digit: U+0030 '0' ..= U+0037 '7'. [`u8`: `is_ascii_octdigit`](is-ascii-octdigit.md).
- Open when `u8` code must check if the value is an ASCII punctuation or symbol character. [`u8`: `is_ascii_punctuation`](is-ascii-punctuation.md).
- Open when `u8` code must check if the value is an ASCII uppercase character: U+0041 'A' ..= U+005A 'Z'. [`u8`: `is_ascii_uppercase`](is-ascii-uppercase.md).
- Open when testing for a space, tab, line feed, form feed or carriage return, or when another definition also counts the vertical tab. [`u8`: `is_ascii_whitespace`](is-ascii-whitespace.md).
- Open when a letter byte is overwritten through `&mut` instead of copied. [`u8`: changing case in place with `make_ascii_uppercase` and `make_ascii_lowercase`](make-ascii-uppercase-and-make-ascii-lowercase.md).
- Open when a letter byte should change case and the original stays as it is. [`u8`: a copy in the other case with `to_ascii_uppercase` and `to_ascii_lowercase`](to-ascii-uppercase-and-to-ascii-lowercase.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
