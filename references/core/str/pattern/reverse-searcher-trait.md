# `std::str::pattern::ReverseSearcher` trait

```rust
pub unsafe trait ReverseSearcher<'a>: Searcher<'a>
```

`std::str::pattern::ReverseSearcher`, also `core::str::pattern::ReverseSearcher`. Nightly-only: `pattern`.

A reverse searcher for a string pattern.

This trait provides methods for searching for non-overlapping
matches of a pattern starting from the back (right) of a string.

It will be implemented by associated [`Searcher`](searcher-trait.md)
types of the [`Pattern`](pattern-trait.md) trait if the pattern supports searching
for it from the back.

The index ranges returned by this trait are not required
to exactly match those of the forward search in reverse.

For the reason why this trait is marked unsafe, see the
parent trait [`Searcher`](searcher-trait.md).

## `next_back`

```rust
fn next_back(&mut self) -> SearchStep
```

Required. Nightly-only: `pattern`.

Performs the next search step starting from the back.

- Returns [`Match(a, b)`](search-step-enum.md) if `haystack[a..b]`
  matches the pattern.
- Returns [`Reject(a, b)`](search-step-enum.md) if `haystack[a..b]`
  can not match the pattern, even partially.
- Returns [`Done`](search-step-enum.md) if every byte of the haystack
  has been visited

The stream of [`Match`](search-step-enum.md) and
[`Reject`](search-step-enum.md) values up to a [`Done`](search-step-enum.md)
will contain index ranges that are adjacent, non-overlapping,
covering the whole haystack, and laying on utf8 boundaries.

A [`Match`](search-step-enum.md) result needs to contain the whole matched
pattern, however [`Reject`](search-step-enum.md) results may be split up
into arbitrary many adjacent fragments. Both ranges may have zero length.

As an example, the pattern `"aaa"` and the haystack `"cbaaaaab"`
might produce the stream
`[Reject(7, 8), Match(4, 7), Reject(1, 4), Reject(0, 1)]`.

## `next_match_back`

```rust
fn next_match_back(&mut self) -> Option<(usize, usize)>
```

Provided. Nightly-only: `pattern`.

Finds the next [`Match`](search-step-enum.md) result.
See [`next_back()`](#next_back).

## `next_reject_back`

```rust
fn next_reject_back(&mut self) -> Option<(usize, usize)>
```

Provided. Nightly-only: `pattern`.

Finds the next [`Reject`](search-step-enum.md) result.
See [`next_back()`](#next_back).

Source: [`pattern.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/pattern.rs#L290).
