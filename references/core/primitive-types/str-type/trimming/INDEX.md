# `str`: trimming and removing prefixes

- Open when removing Unicode whitespace, including line endings, from both ends of user input. [`str`: `trim`](trim.md).
- Open when removing whitespace from only one end of a string, or asking what start means for right-to-left text. [`str`: `trim_start` and `trim_end`](trim-start-and-trim-end.md).
- Open when old code calls these names and should move to `trim_start` and `trim_end`. [`str`: deprecated `trim_left` and `trim_right`](trim-left-and-trim-right.md).
- Open when removing every repeated match of a pattern, such as quotes or digits, from both ends. [`str`: `trim_matches`](trim-matches.md).
- Open when removing every repeated match of a pattern, such as leading zeros, from only one end. [`str`: `trim_start_matches` and `trim_end_matches`](trim-start-matches-and-trim-end-matches.md).
- Open when removing a pattern once from the ends and learning from `None` that it was missing. [`str`: `strip_prefix`, `strip_suffix` and `strip_circumfix`](strip-prefix-strip-suffix-and-strip-circumfix.md).
- Open when removing an optional pattern once and getting the string unchanged when it is missing. [`str`: `trim_prefix` and `trim_suffix`](trim-prefix-and-trim-suffix.md).
- Open when old code calls these names and should move to `trim_start_matches` and `trim_end_matches`. [`str`: deprecated `trim_left_matches` and `trim_right_matches`](trim-left-matches-and-trim-right-matches.md).
- Open when removing only ASCII whitespace from one or both ends, also in a `const` context. [`str`: `trim_ascii`, `trim_ascii_start` and `trim_ascii_end`](trim-ascii-trim-ascii-start-and-trim-ascii-end.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
