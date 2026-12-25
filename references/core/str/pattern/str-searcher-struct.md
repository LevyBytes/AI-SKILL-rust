# `std::str::pattern::StrSearcher` struct

```rust
pub struct StrSearcher<'a, 'b> { /* private fields */ }
```

`std::str::pattern::StrSearcher`, also `core::str::pattern::StrSearcher`. Nightly-only: `pattern`.

Associated type for `<&str as Pattern>::Searcher<'a>`.

## Trait implementations

```rust
impl<'a, 'b> Clone for StrSearcher<'a, 'b>
impl<'a, 'b> Debug for StrSearcher<'a, 'b>
impl<'a, 'b> Searcher<'a> for StrSearcher<'a, 'b>
impl<'a, 'b> ReverseSearcher<'a> for StrSearcher<'a, 'b>
```

Source: [`pattern.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/pattern.rs#L1064).
