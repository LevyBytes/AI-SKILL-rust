# Integer parsing and formatting

- Open when `{:b}`, `{:o}`, `{:x}` or `{:X}` prints an integer and it may be negative. [Integer types: `Binary`, `Octal`, `LowerHex` and `UpperHex` formatting](binary-octal-and-hexadecimal.md).
- Open when turning a number into a string without the dynamic dispatch of `Display`. [Integer types: decimal text in a caller's `NumBuffer` with `format_into`](format-into.md).
- Open when an example of `format_into` with values of `i128` or `u128` is needed. [Integer types: examples of `format_into` for `i128` and `u128`](format-into-examples.md).
- Open when digits arrive as `&[u8]` and become an integer without a `&str` in between. [Integer types: parsing byte slices with `from_ascii_bytes` and `from_ascii_bytes_radix`](from-ascii-bytes-and-from-ascii-bytes-radix.md).
- Open when text in decimal or another base becomes an integer, or when checking which signs, spaces and underscores fail: `from_str_radix`. [Integer types: `from_str_radix`](from-str-radix.md).
- Open when text in decimal or another base becomes an integer, or when checking which signs, spaces and underscores fail: `FromStr`. [Integer types: `FromStr`](fromstr.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
