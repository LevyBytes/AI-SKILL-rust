# `proc_macro::ToTokens` trait

```rust
pub trait ToTokens
```

`proc_macro::ToTokens`. Nightly-only: `proc_macro_totokens`.

Types that can be interpolated inside a [`quote!`](quote.md#quote) invocation.

## `to_tokens`

```rust
fn to_tokens(&self, tokens: &mut TokenStream)
```

Required. Nightly-only: `proc_macro_totokens`.

Write `self` to the given `TokenStream`.

### Example

Example implementation for a struct representing Rust paths like
`std::cmp::PartialEq`:

```rust
#![feature(proc_macro_totokens)]

use std::iter;
use proc_macro::{Spacing, Punct, TokenStream, TokenTree, ToTokens};

pub struct Path {
    pub global: bool,
    pub segments: Vec<PathSegment>,
}

impl ToTokens for Path {
    fn to_tokens(&self, tokens: &mut TokenStream) {
        for (i, segment) in self.segments.iter().enumerate() {
            if i > 0 || self.global {
                // Double colon `::`
                tokens.extend(iter::once(TokenTree::from(Punct::new(':', Spacing::Joint))));
                tokens.extend(iter::once(TokenTree::from(Punct::new(':', Spacing::Alone))));
            }
            segment.to_tokens(tokens);
        }
    }
}
#
# pub struct PathSegment;
#
# impl ToTokens for PathSegment {
#     fn to_tokens(&self, tokens: &mut TokenStream) {
#         unimplemented!()
#     }
# }
```

## `to_token_stream`

```rust
fn to_token_stream(&self) -> TokenStream
```

Provided. Nightly-only: `proc_macro_totokens`.

Convert `self` directly into a `TokenStream` object.

This method is implicitly implemented using `to_tokens`, and acts as a
convenience method for consumers of the `ToTokens` trait.

## `into_token_stream`

```rust
fn into_token_stream(self) -> TokenStream
where
    Self: Sized,
```

Provided. Nightly-only: `proc_macro_totokens`.

Convert `self` directly into a `TokenStream` object.

This method is implicitly implemented using `to_tokens`, and acts as a
convenience method for consumers of the `ToTokens` trait.

Source: [`to_tokens.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/to_tokens.rs#L11).
