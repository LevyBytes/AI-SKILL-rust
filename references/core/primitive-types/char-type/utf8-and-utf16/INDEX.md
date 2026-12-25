# `char`: UTF-8 and UTF-16 encoding

- Open when sizing a buffer that must hold any single encoded character. [`char`: `MAX_LEN_UTF8` and `MAX_LEN_UTF16`](max-len-utf8-and-max-len-utf16.md).
- Open when decoding text and standing in U+FFFD for what is not valid, or asking where � comes from. [`char`: `REPLACEMENT_CHARACTER`](replacement-character.md).
- Open when turning 16-bit units into characters and handling unpaired surrogates. [`char`: `decode_utf16`](decode-utf16.md).
- Open when computing how many bytes or 16-bit units one character needs, for example to advance an index. [`char`: `len_utf8` and `len_utf16`](len-utf8-and-len-utf16.md).
- Open when writing one character into a byte or `u16` buffer, or getting a `&str` from it without allocating. [`char`: `encode_utf8` and `encode_utf16`](encode-utf8-and-encode-utf16.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
