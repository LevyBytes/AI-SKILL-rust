# `std::fmt::Formatter` struct and its methods

- Open when learning what the `f` argument of a `fmt` method represents. [`std::fmt::Formatter` struct](formatter-struct.md).
- Open when a formatter must be created or rebuilt with other settings, or its current settings read as one value. [`Formatter`: `new`, `with_options` and `options`](new-with-options-and-options.md).
- Open when a custom `Display` impl should respect the width, fill and precision a caller writes in the format string. [`Formatter`: padding with `pad` and `pad_integral`](pad-and-pad-integral.md).
- Open when a `fmt` method writes raw text or uses `write!` on its formatter. [`Formatter`: `write_str` and `write_fmt`](write-str-and-write-fmt.md).
- Open when a custom impl prints differently for `{:#}` or fills with zeros for `{:08}`. [`Formatter`: the `#` and `0` flags with `alternate`, `sign_aware_zero_pad` and deprecated `flags`](alternate-and-sign-aware-zero-pad.md).
- Open when a custom impl aligns its own output and needs the requested padding character and side. [`Formatter`: reading `fill` and `align`](fill-and-align.md).
- Open when a custom impl reacts to numbers such as `{:10.2}` in the format string. [`Formatter`: reading `width` and `precision`](width-and-precision.md).
- Open when a custom numeric impl should print a leading `+` when `{:+}` was requested. [`Formatter`: `sign`, `sign_plus` and `sign_minus`](sign-sign-plus-and-sign-minus.md).
- Open when a handwritten `Debug` impl should print named fields the way the derive does. [`Formatter`: `debug_struct`](debug-struct.md).
- Open when a handwritten `Debug` impl should print unnamed fields in parentheses. [`Formatter`: `debug_tuple`](debug-tuple.md).
- Open when a handwritten `Debug` impl should print a sequence in square brackets. [`Formatter`: `debug_list`](debug-list.md).
- Open when a handwritten `Debug` impl should print items in braces, or mimic a `match` with nested builders. [`Formatter`: `debug_set`](debug-set.md).
- Open when a handwritten `Debug` impl should print key and value pairs in braces. [`Formatter`: `debug_map`](debug-map.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
