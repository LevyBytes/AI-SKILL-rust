# `proc_macro::TokenTree` enum

`proc_macro::TokenTree`.

```rust
pub enum TokenTree {
    Group(Group),
    Ident(Ident),
    Punct(Punct),
    Literal(Literal),
}
```

Stable since 1.29.0.

A single token or a delimited sequence of token trees (e.g., `[1, (), ..]`).

## Variants

- **`Group`**: A token stream surrounded by bracket delimiters.
- **`Ident`**: An identifier.
- **`Punct`**: A single punctuation character (`+`, `,`, `$`, etc.).
- **`Literal`**: A literal character (`'a'`), string (`"hello"`), number (`2.3`), etc.

## Trait implementations

```rust
impl ToTokens for TokenTree
impl From<TokenTree> for TokenStream
impl FromIterator<TokenTree> for TokenStream
impl Extend<TokenTree> for TokenStream
impl Clone for TokenTree
impl !Send for TokenTree
impl !Sync for TokenTree
impl Debug for TokenTree
impl From<Group> for TokenTree
impl From<Ident> for TokenTree
impl From<Punct> for TokenTree
impl From<Literal> for TokenTree
impl Display for TokenTree
```

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L784).
