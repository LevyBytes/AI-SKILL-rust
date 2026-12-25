# `proc_macro::Group` struct, with its methods and its trait implementations

- Open when reading the declaration and main documentation of `Group`, a delimited token stream. [`proc_macro::Group` struct](group-struct.md).
- Open when wrapping tokens in parentheses, braces or brackets, or reading what such a group holds. [`Group`: `new`, `delimiter` and `stream`](new-delimiter-and-stream.md).
- Open when an error should point at a whole delimited group or at one of its delimiters. [`Group`: `span`, `span_open`, `span_close` and `set_span`](span-span-open-span-close-and-set-span.md).
- Open when `Group` is used through `Display`: prints the group as a string that should be losslessly convertible back into the same group (modulo spans). [`Group` implementations of `Display`](impl-display.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
