# `std::str` part of `alloc`: `str` methods that allocate

- Open when bytes in a `Box<[u8]>` are known to be valid UTF-8 and should become a `Box<str>` without a check. [`alloc::str` module](str-module.md).
- Open when a boxed string slice should become a `String` or its raw bytes without a copy. [`str`: converting a `Box<str>` with `into_string` and `into_boxed_bytes`](into-string-and-into-boxed-bytes.md).
- Open when a new string should have all, or only the first few, matches of a pattern exchanged. [`str`: replacing text with `replace` and `replacen`](replace-and-replacen.md).
- Open when text in any script needs a lower-case copy. [`str`: `to_lowercase`](to-lowercase.md).
- Open when a single word should start with a title-case letter followed by lower case. [`str`: `word_to_titlecase`](word-to-titlecase.md).
- Open when text in any script needs an upper-case copy. [`str`: `to_uppercase`](to-uppercase.md).
- Open when strings are compared without regard to case. [`str`: `to_casefold_unnormalized`](to-casefold-unnormalized.md).
- Open when a string is repeated a number of times in a new `String`. [`str`: `repeat`](repeat.md).
- Open when text needs an upper-case or lower-case copy and non-ASCII letters should stay unchanged. [`str`: ASCII case copies with `to_ascii_uppercase` and `to_ascii_lowercase`](to-ascii-uppercase-and-to-ascii-lowercase.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
