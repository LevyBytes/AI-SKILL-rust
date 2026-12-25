# `proc_macro::Ident` struct

`proc_macro::Ident`.

```rust
pub struct Ident(/* private fields */);
```

Stable since 1.29.0.

An identifier (`ident`).

## Trait implementations

```rust
impl ToTokens for Ident
impl Extend<Ident> for TokenStream
impl From<Ident> for TokenTree
impl Clone for Ident
impl Display for Ident
impl Debug for Ident
```

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L1170).
