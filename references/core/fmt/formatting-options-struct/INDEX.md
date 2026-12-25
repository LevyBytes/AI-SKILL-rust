# `std::fmt::FormattingOptions` struct and its methods

- Open when format flags should exist as a value of their own before any output target is chosen. [`std::fmt::FormattingOptions` struct](formatting-options-struct.md).
- Open when building formatting settings in code, starting from what a plain `{}` means. [`FormattingOptions`: `new` and `Default`](new-and-default.md).
- Open when the `+` or `-` flag is set, removed or read in code. [`FormattingOptions`: `sign` and `get_sign`](sign-and-get-sign.md).
- Open when the `#` or `0` flag is switched on, off or read in code. [`FormattingOptions`: `alternate`, `sign_aware_zero_pad` and their getters](alternate-and-sign-aware-zero-pad.md).
- Open when the padding character or the side text is placed on is chosen in code. [`FormattingOptions`: `fill`, `align` and their getters](fill-and-align.md).
- Open when a minimum field size or a number of decimals is chosen in code. [`FormattingOptions`: `width`, `precision` and their getters](width-and-precision.md).
- Open when `{:x?}` or `{:X?}` output for numbers inside debug text is switched on or read in code. [`FormattingOptions`: `debug_as_hex`, `get_debug_as_hex` and the `DebugAsHex` enum](debug-as-hex-and-get-debug-as-hex.md).
- Open when a `Formatter` is needed outside a `fmt` method, writing to a chosen string or buffer. [`FormattingOptions`: `create_formatter`](create-formatter.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
