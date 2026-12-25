# `proc_macro::TokenTree` enum, with its methods and its trait implementations

- Open when reading the declaration and main documentation of `TokenTree`, a single token or a delimited sequence of token trees (e.g., `[1, (), ..]`). [`proc_macro::TokenTree` enum](token-tree-enum.md).
- Open when reading or replacing the source location of any kind of token without matching on its variant. [`TokenTree`: `span` and `set_span`](span-and-set-span.md).
- Open when one token or an iterator of tokens must become a stream. [`TokenTree`: conversion into `TokenStream` with `From` and `FromIterator`](impl-from-and-from-iterator.md).
- Open when logging a token or turning it back into source text. [`TokenTree`: printing with `Debug` and `Display`](impl-debug-and-display.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
