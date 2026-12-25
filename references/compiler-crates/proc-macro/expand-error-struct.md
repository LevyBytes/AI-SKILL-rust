# `proc_macro::ExpandError` struct

```rust
#[non_exhaustive]
pub struct ExpandError;
```

`proc_macro::ExpandError`. Nightly-only: `proc_macro_expand`.

Error returned from `TokenStream::expand_expr`.

## Trait implementations

```rust
impl Debug for ExpandError
impl Display for ExpandError
impl Error for ExpandError
impl !Send for ExpandError
impl !Sync for ExpandError
```

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L270).
