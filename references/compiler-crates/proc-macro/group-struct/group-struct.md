# `proc_macro::Group` struct

`proc_macro::Group`.

```rust
pub struct Group(/* private fields */);
```

Stable since 1.29.0.

A delimited token stream.

A `Group` internally contains a `TokenStream` which is surrounded by `Delimiter`s.

## Trait implementations

```rust
impl ToTokens for Group
impl Extend<Group> for TokenStream
impl From<Group> for TokenTree
impl Clone for Group
impl !Send for Group
impl !Sync for Group
impl Display for Group
impl Debug for Group
```

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L904).
