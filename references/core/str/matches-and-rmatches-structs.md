# `std::str::Matches` and `RMatches` structs

## `Matches` struct

```rust
pub struct Matches<'a, P: Pattern>(/* private fields */);
```

`std::str::Matches`, also `core::str::Matches`. Stable since 1.2.0.

Created with the method [`matches`](../primitive-types/str-type/searching/matches-and-rmatches.md#matches).

### Trait implementations

```rust
impl<'a, P> Debug for Matches<'a, P> where P: Pattern<Searcher<'a>: Debug>
impl<'a, P: Pattern> Iterator for Matches<'a, P>
impl<'a, P> Clone for Matches<'a, P> where P: Pattern<Searcher<'a>: Clone>
impl<'a, P: Pattern> FusedIterator for Matches<'a, P>
impl<'a, P> DoubleEndedIterator for Matches<'a, P> where P: Pattern<Searcher<'a>: DoubleEndedSearcher<'a>>
```

## `RMatches` struct

```rust
pub struct RMatches<'a, P: Pattern>(/* private fields */);
```

`std::str::RMatches`, also `core::str::RMatches`. Stable since 1.2.0.

Created with the method [`rmatches`](../primitive-types/str-type/searching/matches-and-rmatches.md#rmatches).

### Trait implementations

```rust
impl<'a, P> Debug for RMatches<'a, P> where P: Pattern<Searcher<'a>: Debug>
impl<'a, P> Iterator for RMatches<'a, P> where P: Pattern<Searcher<'a>: ReverseSearcher<'a>>
impl<'a, P> Clone for RMatches<'a, P> where P: Pattern<Searcher<'a>: Clone>
impl<'a, P> FusedIterator for RMatches<'a, P> where P: Pattern<Searcher<'a>: ReverseSearcher<'a>>
impl<'a, P> DoubleEndedIterator for RMatches<'a, P> where P: Pattern<Searcher<'a>: DoubleEndedSearcher<'a>>
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/iter.rs#L1135).
