# `proc_macro::LexError` struct

```rust
pub struct LexError(/* private fields */);
```

`proc_macro::LexError`. Stable since 1.15.0.

Error returned from `TokenStream::from_str`.

The contained error message is explicitly not guaranteed to be stable in any way,
and may change between Rust versions or across compilations.

## Trait implementations

```rust
impl Debug for LexError
impl Display for LexError
impl Error for LexError
impl !Send for LexError
impl !Sync for LexError
```

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L249).
