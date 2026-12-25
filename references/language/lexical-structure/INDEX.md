# Lexical structure

- Open when a source file has an unusual encoding or line endings, and what the compiler does before reading tokens matters. [Input format: UTF-8, byte order mark, CRLF and tokenization](input-format.md).
- Open when a source file starts with `#!` and must not be mistaken for an inner attribute. [Shebang line](shebang.md).
- Open when a lexer or macro needs the overview of what source text is broken into. [Tokens: the kinds of tokens](tokens.md).
- Open when a word such as `async` or `dyn` cannot be used as a name. [Keywords: strict keywords](strict-keywords.md).
- Open when an unused word such as `try`, `gen`, `yield` or `abstract` is refused as a name. [Reserved keywords](reserved-keywords.md).
- Open when a word such as `union`, `safe`, `raw` or `macro_rules` is special in one place and a plain name elsewhere. [Weak keywords](weak-keywords.md).
- Open when naming something with non-ASCII letters, or with a keyword through `r#`. [Identifiers: allowed characters, normalization and raw identifiers](identifiers.md).
- Open when nesting block comments, or when a doc comment turns into a `doc` attribute in the wrong place. [Comments: line, block and doc comments](comments.md).
- Open when asking which Unicode characters separate tokens and whether spacing can change meaning. [Whitespace](whitespace.md).
- Open when the exact spelling, prefix, suffix or escapes of a character, string, byte or number in source code are in question. [Literal tokens](literals/INDEX.md).
- Open when a lexer or macro meets `'a`, or a keyword is needed as a lifetime through `'r#`. [Lifetimes and loop labels](lifetimes-and-loop-labels.md).
- Open when looking up the name of a symbol token such as `=>`, `..=` or `@`, or of a bracket pair. [Punctuation and delimiters](punctuation-and-delimiters.md).
- Open when `#"text"#` or `##` is an error, mostly in macro input of the 2024 edition. [Reserved tokens and reserved guards](reserved-tokens-and-guards.md).
- Open when an identifier directly in front of a quote or `#`, such as `k"text"` or `z#x`, is an error. [Reserved prefixes](reserved-prefixes.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
