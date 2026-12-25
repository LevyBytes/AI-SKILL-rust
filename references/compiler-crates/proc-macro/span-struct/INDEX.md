# `proc_macro::Span` struct, with its methods

- Open when reading the declaration and main documentation of `Span`, a region of source code, along with macro expansion information. [`proc_macro::Span` struct](span-struct.md).
- Open when names that a macro generates should see, or not see, the variables of the calling code, or one span should combine a place with another span's hygiene. [`Span`: name resolution with `call_site`, `def_site`, `mixed_site`, `resolved_at` and `located_at`](hygiene-call-site-def-site-and-resolved-at.md).
- Open when a macro looks up the file it was called from, the text as it was typed, or the macro call that produced a token. [`Span`: origin with `file`, `local_file`, `source_text`, `parent` and `source`](origin-file-source-text-and-parent.md).
- Open when a macro needs the line and column of its input, or one span that covers several tokens. [`Span`: position with `start`, `end`, `line`, `column`, `byte_range` and `join`](position-start-end-line-column-and-join.md).
- Open when a macro points a compiler message at its input, or a test compares or prints spans. [`Span`: reporting with `error`, `warning`, `note` and `help`, comparing with `eq` and `Debug` output](diagnostics-eq-and-debug.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
