# `std::str::pattern::Searcher` trait

```rust
pub unsafe trait Searcher<'a>
```

`std::str::pattern::Searcher`, also `core::str::pattern::Searcher`. Nightly-only: `pattern`.

A searcher for a string pattern.

This trait provides methods for searching for non-overlapping
matches of a pattern starting from the front (left) of a string.

It will be implemented by associated `Searcher`
types of the [`Pattern`](pattern-trait.md) trait.

The trait is marked unsafe because the indices returned by the
[`next()`](#next) methods are required to lie on valid utf8
boundaries in the haystack. This enables consumers of this trait to
slice the haystack without additional runtime checks.

## `haystack`

```rust
fn haystack(&self) -> &'a str
```

Required. Nightly-only: `pattern`.

Getter for the underlying string to be searched in

Will always return the same [`&str`](../../primitive-types/str-type/str-type.md).

## `next`

```rust
fn next(&mut self) -> SearchStep
```

Required. Nightly-only: `pattern`.

Performs the next search step starting from the front.

- Returns [`Match(a, b)`](search-step-enum.md) if `haystack[a..b]` matches
  the pattern.
- Returns [`Reject(a, b)`](search-step-enum.md) if `haystack[a..b]` can
  not match the pattern, even partially.
- Returns [`Done`](search-step-enum.md) if every byte of the haystack has
  been visited.

The stream of [`Match`](search-step-enum.md) and
[`Reject`](search-step-enum.md) values up to a [`Done`](search-step-enum.md)
will contain index ranges that are adjacent, non-overlapping,
covering the whole haystack, and laying on utf8 boundaries.

A [`Match`](search-step-enum.md) result needs to contain the whole matched
pattern, however [`Reject`](search-step-enum.md) results may be split up
into arbitrary many adjacent fragments. Both ranges may have zero length.

As an example, the pattern `"aaa"` and the haystack `"cbaaaaab"`
might produce the stream
`[Reject(0, 1), Reject(1, 2), Match(2, 5), Reject(5, 8)]`

## `next_match`

```rust
fn next_match(&mut self) -> Option<(usize, usize)>
```

Provided. Nightly-only: `pattern`.

Finds the next [`Match`](search-step-enum.md) result. See [`next()`](#next).

Unlike [`next()`](#next), there is no guarantee that the returned ranges
of this and [`next_reject`](#next_reject) will overlap. This will return
`(start_match, end_match)`, where start_match is the index of where
the match begins, and end_match is the index after the end of the match.

## `next_reject`

```rust
fn next_reject(&mut self) -> Option<(usize, usize)>
```

Provided. Nightly-only: `pattern`.

Finds the next [`Reject`](search-step-enum.md) result. See [`next()`](#next)
and [`next_match()`](#next_match).

Unlike [`next()`](#next), there is no guarantee that the returned ranges
of this and [`next_match`](#next_match) will overlap.

Source: [`pattern.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/pattern.rs#L213).
