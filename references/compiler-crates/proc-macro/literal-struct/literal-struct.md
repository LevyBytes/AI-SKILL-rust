# `proc_macro::Literal` struct

`proc_macro::Literal`.

```rust
pub struct Literal(/* private fields */);
```

Stable since 1.29.0.

A literal string (`"hello"`), byte string (`b"hello"`), C string (`c"hello"`),
character (`'a'`), byte character (`b'a'`), an integer or floating point number
with or without a suffix (`1`, `1u8`, `2.3`, `2.3f32`).
Boolean literals like `true` and `false` do not belong here, they are `Ident`s.

## Trait implementations

```rust
impl ToTokens for Literal
impl Extend<Literal> for TokenStream
impl From<Literal> for TokenTree
impl Clone for Literal
impl FromStr for Literal
impl Display for Literal
impl Debug for Literal
```

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L1260).
