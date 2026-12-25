# `TokenTree`: conversion into `TokenStream` with `From` and `FromIterator`

## `From<TokenTree>` for `TokenStream`

```rust
impl From<TokenTree> for TokenStream
```

Stable since 1.29.0.

Creates a token stream containing a single token tree.

## `FromIterator<TokenTree>` for `TokenStream`

```rust
impl FromIterator<TokenTree> for TokenStream
```

Stable since 1.29.0.

Collects a number of token trees into a single stream.

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L390).
