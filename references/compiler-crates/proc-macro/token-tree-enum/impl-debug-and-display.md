# `TokenTree`: printing with `Debug` and `Display`

## `Debug` for `TokenTree`

```rust
impl Debug for TokenTree
```

Stable since 1.29.0.

Prints token tree in a form convenient for debugging.

## `Display` for `TokenTree`

```rust
impl Display for TokenTree
```

Stable since 1.29.0.

Prints the token tree as a string that is supposed to be losslessly convertible back
into the same token tree (modulo spans), except for possibly `TokenTree::Group`s
with `Delimiter::None` delimiters and negative numeric literals.

Note: the exact form of the output is subject to change, e.g. there might
be changes in the whitespace used between tokens. Therefore, you should
*not* do any kind of simple substring matching on the output string (as
produced by `to_string`) to implement a proc macro, because that matching
might stop working if such changes happen. Instead, you should work at the
`TokenTree` level, e.g. matching against `TokenTree::Ident`,
`TokenTree::Punct`, or `TokenTree::Literal`.

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L835).
