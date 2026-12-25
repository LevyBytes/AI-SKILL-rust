# `TokenStream`: building with `new`, `From<TokenTree>` and `FromIterator`, and `is_empty`

## `new`

```rust
pub fn new() -> TokenStream
```

`impl TokenStream`. Stable since 1.29.0.

Returns an empty `TokenStream` containing no token trees.

## `is_empty`

```rust
pub fn is_empty(&self) -> bool
```

`impl TokenStream`. Stable since 1.29.0.

Checks if this `TokenStream` is empty.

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

## `FromIterator<TokenStream>` for `TokenStream`

```rust
impl FromIterator<TokenStream> for TokenStream
```

Stable since 1.15.0.

A "flattening" operation on token streams, collects token trees
from multiple token streams into a single stream.

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L291).
