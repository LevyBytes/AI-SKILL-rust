# Edition parsing: keywords and edition hygiene

For the most part, the lexer is edition-agnostic.
Within [`Lexer`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_parse/lexer/struct.Lexer.html), tokens can be modified based on edition-specific behavior.
For example, C-String literals like `c"foo"` are split into multiple tokens in editions before 2021.
This is also where things like reserved prefixes are handled for the 2021 edition.

Edition-specific parsing is relatively rare.
One example is `async fn` which checks the span of the
token to determine if it is the 2015 edition, and emits an error in that case.
This can only be done if the syntax was already invalid.

If you need to do edition checking in the parser, you will normally want to look at the edition of
the token, see [Edition hygiene](#edition-hygiene).
In some rare cases you may instead need to check the global edition from [`ParseSess::edition`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_session/parse/struct.ParseSess.html#structfield.edition).

Most edition-specific parsing behavior is handled with [migration lints](migration-lints.md#migration-lints) instead of in the parser.
This is appropriate when there is a *change* in syntax (as opposed to new syntax).
This allows the old syntax to continue to work on previous editions.
The lint then checks for the change in behavior.
On older editions, the lint pass should emit the migration lint to help with migrating to new
editions.
On newer editions, your code should emit a hard error with `emit_err` instead.
For example, the deprecated `start...end` pattern syntax emits the
[`ellipsis_inclusive_range_patterns`](../../../compiler/lint-list/editions/ellipsis-inclusive-range-patterns-lint.md) lint on editions before 2021, and in 2021 is an hard error via
the `emit_err` method.

## Keywords

New keywords can be introduced across an edition boundary.
This is implemented by functions like [`Symbol::is_used_keyword_conditional`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/symbol/struct.Symbol.html#method.is_used_keyword_conditional), which rely on the
ordering of how the keywords are defined.

When new keywords are introduced, the [`keyword_idents`](../../../compiler/lint-list/renamed-lints.md#keyword-idents) lint should be updated so that automatic
migrations can transition code that might be using the keyword as an identifier (see
[`KeywordIdents`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint/builtin/struct.KeywordIdents.html)).
An alternative to consider is to implement the keyword as a weak keyword if the position it is used
is sufficient to distinguish it.

An additional option to consider is the `k#` prefix which was introduced in [RFC 3101](https://rust-lang.github.io/rfcs/3101-reserved_prefixes.html).
This allows the use of a keyword in editions *before* the edition where the keyword is introduced.
This is currently not implemented.

## Edition hygiene

Spans are marked with the edition of the crate that the span came from.
See [Macro hygiene](../../../editions/what-are-editions/migrating-macros-doctests-and-generated-code.md#macro-hygiene) in the Edition Guide for a user-centric description of what this means.

You should normally use the edition from the token span instead of looking at the global `Session`
edition.
For example, use `span.edition().at_least_rust_2021()` instead of `sess.at_least_rust_2021()`.
This helps ensure that macros behave correctly when used across crates.

Source: [`editions`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/guides/editions.md#edition-parsing).
