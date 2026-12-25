# `[u8]` slices as ASCII and UTF-8 text

- Open when turning a slice of `ascii::Char` into a string slice or raw bytes without a check. [`[ascii::Char]`: `as_str` and `as_bytes`](as-str-and-as-bytes-on-ascii-chars.md).
- Open when testing whether all bytes are below 128, or viewing them as a slice of `ascii::Char`. [`[u8]`: `is_ascii`, `as_ascii` and `as_ascii_unchecked`](is-ascii-as-ascii-and-as-ascii-unchecked.md).
- Open when comparing two byte strings without regard to the case of ASCII letters. [`[u8]`: `eq_ignore_ascii_case`](eq-ignore-ascii-case.md).
- Open when changing the letter case of a byte buffer in place. [`[u8]`: `make_ascii_uppercase` and `make_ascii_lowercase`](make-ascii-uppercase-and-make-ascii-lowercase.md).
- Open when printing arbitrary bytes readably, with escapes such as `\n` and `\x9d` for what is not printable ASCII. [`[u8]`: `escape_ascii`](escape-ascii.md).
- Open when removing whitespace bytes from one or both ends of a byte string. [`[u8]`: `trim_ascii`, `trim_ascii_start` and `trim_ascii_end`](trim-ascii-trim-ascii-start-and-trim-ascii-end.md).
- Open when breaking a byte string into words without converting it to `str` first. [`[u8]`: `split_ascii_whitespace`](split-ascii-whitespace.md).
- Open when decoding bytes that are mostly UTF-8 and handling the invalid parts apart. [`[u8]`: `utf8_chunks`](utf8-chunks.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
