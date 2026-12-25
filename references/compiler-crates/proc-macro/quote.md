# `proc_macro::quote!`, `quote` and `quote_span`

## `quote`

```rust
pub fn quote(stream: TokenStream) -> TokenStream
```

`proc_macro::quote`. Nightly-only: `proc_macro_quote`.

Quote a `TokenStream` into a `TokenStream`.
This is the actual implementation of the `quote!()` proc macro.

It is loaded by the compiler in `register_builtin_macros`.

## `quote_span`

```rust
pub fn quote_span(proc_macro_crate: TokenStream, span: Span) -> TokenStream
```

`proc_macro::quote_span`. Nightly-only: `proc_macro_quote`.

Quote a `Span` into a `TokenStream`.
This is needed to implement a custom quoter.

## `quote!`

```rust
pub macro quote($($t:tt)*) {
    ...
}
```

`proc_macro::quote`. Nightly-only: `proc_macro_quote`.

`quote!(..)` accepts arbitrary tokens and expands into a `TokenStream` describing the input.
For example, `quote!(a + b)` will produce an expression, that, when evaluated, constructs
the `TokenStream` `[Ident("a"), Punct('+', Alone), Ident("b")]`.

Unquoting is done with `$`, and works by taking the single next ident as the unquoted term.
To quote `$` itself, use `$$`.

Source: [`quote.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/quote.rs#L279), [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs).
