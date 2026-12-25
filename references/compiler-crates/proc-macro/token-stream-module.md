# `proc_macro::token_stream` module

## `token_stream` module

Module `proc_macro::token_stream`. Stable since 1.29.0.

Public implementation details for the `TokenStream` type, such as iterators.

## `IntoIter` struct

```rust
pub struct IntoIter(/* private fields */);
```

`proc_macro::token_stream::IntoIter`. Stable since 1.29.0.

An iterator over `TokenStream`'s `TokenTree`s.
The iteration is "shallow", e.g., the iterator doesn't recurse into delimited groups,
and returns whole groups as token trees.

### Trait implementations

```rust
impl Clone for IntoIter
impl Iterator for IntoIter
```

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L531).
