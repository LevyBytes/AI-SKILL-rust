# `std::str::pattern::SearchStep` enum

```rust
pub enum SearchStep {
    Match(usize, usize),
    Reject(usize, usize),
    Done,
}
```

`std::str::pattern::SearchStep`, also `core::str::pattern::SearchStep`. Nightly-only: `pattern`.

Result of calling [`Searcher::next()`](searcher-trait.md#next) or [`ReverseSearcher::next_back()`](reverse-searcher-trait.md#next_back).

## Variants

**`Match`**: Expresses that a match of the pattern has been found at
`haystack[a..b]`.

**`Reject`**: Expresses that `haystack[a..b]` has been rejected as a possible match
of the pattern.

Note that there might be more than one `Reject` between two `Match`es,
there is no requirement for them to be combined into one.

**`Done`**: Expresses that every byte of the haystack has been visited, ending
the iteration.

## Trait implementations

```rust
impl Copy for SearchStep
impl Clone for SearchStep
impl Eq for SearchStep
impl StructuralPartialEq for SearchStep
impl PartialEq for SearchStep
impl Debug for SearchStep
```

Source: [`pattern.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/pattern.rs#L186).
