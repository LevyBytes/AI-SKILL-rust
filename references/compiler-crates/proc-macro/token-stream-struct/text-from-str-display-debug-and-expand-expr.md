# `TokenStream`: text and literals through `FromStr`, `Display`, `Debug` and `expand_expr`

## `FromStr` for `TokenStream`

```rust
impl FromStr for TokenStream
```

Stable since 1.15.0.

Attempts to break the string into tokens and parse those tokens into a token stream.
May fail for a number of reasons, for example, if the string contains unbalanced delimiters
or characters not existing in the language.
All tokens in the parsed stream get `Span::call_site()` spans.

NOTE: some errors may cause panics instead of returning `LexError`. We reserve the right to
change these errors into `LexError`s later.

## `Display` for `TokenStream`

```rust
impl Display for TokenStream
```

Stable since 1.15.0.

Prints the token stream as a string that is supposed to be losslessly convertible back
into the same token stream (modulo spans), except for possibly `TokenTree::Group`s
with `Delimiter::None` delimiters and negative numeric literals.

Note: the exact form of the output is subject to change, e.g. there might
be changes in the whitespace used between tokens. Therefore, you should
*not* do any kind of simple substring matching on the output string (as
produced by `to_string`) to implement a proc macro, because that matching
might stop working if such changes happen. Instead, you should work at the
`TokenTree` level, e.g. matching against `TokenTree::Ident`,
`TokenTree::Punct`, or `TokenTree::Literal`.

## `Debug` for `TokenStream`

```rust
impl Debug for TokenStream
```

Stable since 1.15.0.

Prints tokens in a form convenient for debugging.

## `expand_expr`

```rust
pub fn expand_expr(&self) -> Result<TokenStream, ExpandError>
```

`impl TokenStream`. Nightly-only: `proc_macro_expand`.

Parses this `TokenStream` as an expression and attempts to expand any
macros within it. Returns the expanded `TokenStream`.

Currently only expressions expanding to literals will succeed, although
this may be relaxed in the future.

NOTE: In error conditions, `expand_expr` may leave macros unexpanded,
report an error, failing compilation, and/or return an `Err(..)`. The
specific behavior for any error condition, and what conditions are
considered errors, is unspecified and may change in the future.

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L329).
