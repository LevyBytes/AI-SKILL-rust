# `proc_macro::TokenStream` struct, with its methods and its trait implementations

- Open when reading the declaration and main documentation of `TokenStream`, the main type provided by this crate, representing an abstract stream of tokens, or, more specifically, a sequence of token trees. [`proc_macro::TokenStream` struct](token-stream-struct.md).
- Open when a macro collects tokens or whole streams into its result, or checks that it got no input. [`TokenStream`: building with `new`, `From<TokenTree>` and `FromIterator`, and `is_empty`](building-new-is-empty-from-and-from-iterator.md).
- Open when a macro parses generated source text, prints its input for debugging or expands an argument such as `concat!()` to a literal. [`TokenStream`: text and literals through `FromStr`, `Display`, `Debug` and `expand_expr`](text-from-str-display-debug-and-expand-expr.md).
- Open when a bound or conversion depends on which traits `TokenStream` implements. [Traits implemented by `TokenStream`](implemented-traits.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
