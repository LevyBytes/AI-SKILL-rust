# `Group` implementations of `Display`

```rust
impl Display for Group
```

Stable since 1.29.0.

Prints the group as a string that should be losslessly convertible back
into the same group (modulo spans), except for possibly `TokenTree::Group`s
with `Delimiter::None` delimiters.

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L1025).
