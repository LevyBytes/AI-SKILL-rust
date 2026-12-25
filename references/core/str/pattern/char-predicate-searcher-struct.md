# `std::str::pattern::CharPredicateSearcher` struct

```rust
pub struct CharPredicateSearcher<'a, F>(/* private fields */)
where
    F: FnMut(char) -> bool,;
```

`std::str::pattern::CharPredicateSearcher`, also `core::str::pattern::CharPredicateSearcher`. Nightly-only: `pattern`.

Associated type for `<F as Pattern>::Searcher<'a>`.

## Trait implementations

```rust
impl<'a, F> Clone for CharPredicateSearcher<'a, F> where F: FnMut(char) -> bool + Clone
impl<F> Debug for CharPredicateSearcher<'_, F> where F: FnMut(char) -> bool
impl<'a, F> Searcher<'a> for CharPredicateSearcher<'a, F> where F: FnMut(char) -> bool
impl<'a, F> ReverseSearcher<'a> for CharPredicateSearcher<'a, F> where F: FnMut(char) -> bool
impl<'a, F> DoubleEndedSearcher<'a> for CharPredicateSearcher<'a, F> where F: FnMut(char) -> bool
```

Source: [`pattern.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/pattern.rs#L904).
