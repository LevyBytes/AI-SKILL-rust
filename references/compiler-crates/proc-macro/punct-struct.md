# `proc_macro::Punct` struct

`proc_macro::Punct`.

```rust
pub struct Punct(/* private fields */);
```

Stable since 1.29.0.

A `Punct` is a single punctuation character such as `+`, `-` or `#`.

Multi-character operators like `+=` are represented as two instances of `Punct` with different
forms of `Spacing` returned.

## Trait implementations

```rust
impl ToTokens for Punct
impl Extend<Punct> for TokenStream
impl From<Punct> for TokenTree
impl Clone for Punct
impl !Send for Punct
impl !Sync for Punct
impl Display for Punct
impl Debug for Punct
impl PartialEq<char> for Punct
impl PartialEq<Punct> for char
```

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L1048).
