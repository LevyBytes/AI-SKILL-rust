# Rust 2024: `rustfmt` changes

The following chapters detail changes to Rustfmt in the 2024 Edition.

- Open when choosing formatting rules apart from the language edition, with `style_edition` or `--style-edition`. [Rustfmt: style edition](rustfmt-style-edition.md).
- Open when `cargo fmt` changes much code after an upgrade, and how to apply that in one step. [Rustfmt: formatting fixes: summary, details and migration](formatting-fixes-overview.md).
- Open when `rustfmt` moves comments, or changes text inside them. [Don't align unrelated trailing comments after items or at the end of blocks, and don't indent strings in comments](comments-and-strings-in-comments.md).
- Open when lines over the maximum width were left alone by the old formatter. [Long strings don't prevent formatting expressions, and long array and slice patterns are now wrapped](long-strings-and-long-patterns.md).
- Open when a long signature or generics list is indented differently than before. [Fixed indentation of generics in impl blocks, and correct indentation when formatting a complex `fn`](indentation-of-impl-generics-and-complex-fn.md).
- Open when `x.0.0` was written as `x.0 .0` by the formatter. [Avoid extra space in nested tuple indexing expression](nested-tuple-indexing.md).
- Open when formatting of match arms changes with `return`, comments or `#![...]` lines in them. [Fixes in `match` expressions: final semicolons, `=>` in comments and multiple inner attributes](match-expression-fixes.md).
- Open when a short final statement of a block moves onto one line. [Rustfmt: format the last expression-statement as an expression](last-expression-statement.md).
- Open when arguments of a macro call or its matcher are wrapped differently. [Same formatting between function and macro calls, and the off-by-one error for `format_macro_matchers`](macro-calls-and-macro-matchers.md).
- Open when the formatter adds braces around a `loop` passed to a call such as `thread::spawn(|| loop { ... })`. [Force block closures for closures with a single loop body](closures-with-a-single-loop-body.md).
- Open when blank lines between bounds disappear. [Empty lines in where clauses are now removed](empty-lines-in-where-clauses.md).
- Open when `else {` after an attributed `let` moves to another line. [Fixed formatting of a let-else statement with an attribute](let-else-with-an-attribute.md).
- Open when `wrap_comments` breaks documentation lines one character later. [Off-by-one error for wrapping enum variant doc comments](enum-variant-doc-comment-wrapping.md).
- Open when an import such as `r#async` moves to a new place in the list. [Rustfmt: raw identifier sorting](raw-identifier-sorting.md).
- Open when imports with numbers such as `NonZeroU8` and `NonZeroU16`, or with capital letters, are reordered. [Rustfmt: version sorting](version-sorting.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).

Source: [`rustfmt`](https://doc.rust-lang.org/1.100.1/edition-guide/rust-2024/rustfmt.html).
