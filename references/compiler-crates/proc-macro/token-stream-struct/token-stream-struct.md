# `proc_macro::TokenStream` struct

`proc_macro::TokenStream`.

```rust
pub struct TokenStream(/* private fields */);
```

Stable since 1.15.0.

The main type provided by this crate, representing an abstract stream of
tokens, or, more specifically, a sequence of token trees.
The type provides interfaces for iterating over those token trees and, conversely,
collecting a number of token trees into one stream.

This is both the input and output of `#[proc_macro]`, `#[proc_macro_attribute]`
and `#[proc_macro_derive]` definitions.

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L236).
