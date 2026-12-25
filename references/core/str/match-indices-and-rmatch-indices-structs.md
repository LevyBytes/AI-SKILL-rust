# `std::str::MatchIndices` and `RMatchIndices` structs

## `MatchIndices` struct

```rust
pub struct MatchIndices<'a, P: Pattern>(/* private fields */);
```

`std::str::MatchIndices`, also `core::str::MatchIndices`. Stable since 1.5.0.

Created with the method [`match_indices`](../primitive-types/str-type/searching/match-indices-and-rmatch-indices.md#match_indices).

### Trait implementations

```rust
impl<'a, P> Debug for MatchIndices<'a, P> where P: Pattern<Searcher<'a>: Debug>
impl<'a, P: Pattern> Iterator for MatchIndices<'a, P>
impl<'a, P> Clone for MatchIndices<'a, P> where P: Pattern<Searcher<'a>: Clone>
impl<'a, P: Pattern> FusedIterator for MatchIndices<'a, P>
impl<'a, P> DoubleEndedIterator for MatchIndices<'a, P> where P: Pattern<Searcher<'a>: DoubleEndedSearcher<'a>>
```

## `RMatchIndices` struct

```rust
pub struct RMatchIndices<'a, P: Pattern>(/* private fields */);
```

`std::str::RMatchIndices`, also `core::str::RMatchIndices`. Stable since 1.5.0.

Created with the method [`rmatch_indices`](../primitive-types/str-type/searching/match-indices-and-rmatch-indices.md#rmatch_indices).

### Trait implementations

```rust
impl<'a, P> Debug for RMatchIndices<'a, P> where P: Pattern<Searcher<'a>: Debug>
impl<'a, P> Iterator for RMatchIndices<'a, P> where P: Pattern<Searcher<'a>: ReverseSearcher<'a>>
impl<'a, P> Clone for RMatchIndices<'a, P> where P: Pattern<Searcher<'a>: Clone>
impl<'a, P> FusedIterator for RMatchIndices<'a, P> where P: Pattern<Searcher<'a>: ReverseSearcher<'a>>
impl<'a, P> DoubleEndedIterator for RMatchIndices<'a, P> where P: Pattern<Searcher<'a>: DoubleEndedSearcher<'a>>
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/iter.rs#L1078).
