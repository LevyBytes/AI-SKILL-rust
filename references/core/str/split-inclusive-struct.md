# `std::str::SplitInclusive` struct

```rust
pub struct SplitInclusive<'a, P: Pattern>(/* private fields */);
```

`std::str::SplitInclusive`, also `core::str::SplitInclusive`. Stable since 1.51.0.

An iterator over the substrings of a string,
terminated by a substring matching to a predicate function
Unlike `Split`, it contains the matched part as a terminator
of the subslice.

This struct is created by the [`split_inclusive`](../primitive-types/str-type/splitting/split-inclusive.md) method on [`str`](../primitive-types/str-type/str-type.md).
See its documentation for more.

## `remainder`

```rust
pub fn remainder(&self) -> Option<&'a str>
```

`impl<'a, P: Pattern> SplitInclusive<'a, P>`. Nightly-only: `str_split_inclusive_remainder`.

Returns remainder of the split string.

If the iterator is empty, returns `None`.

### Examples

```rust
#![feature(str_split_inclusive_remainder)]
let mut split = "Mary had a little lamb".split_inclusive(' ');
assert_eq!(split.remainder(), Some("Mary had a little lamb"));
split.next();
assert_eq!(split.remainder(), Some("had a little lamb"));
split.by_ref().for_each(drop);
assert_eq!(split.remainder(), None);
```

## Trait implementations

```rust
impl<'a, P: Pattern> Iterator for SplitInclusive<'a, P>
impl<'a, P: Pattern<Searcher<'a>: Debug>> Debug for SplitInclusive<'a, P>
impl<'a, P: Pattern<Searcher<'a>: Clone>> Clone for SplitInclusive<'a, P>
impl<'a, P: Pattern<Searcher<'a>: DoubleEndedSearcher<'a>>> DoubleEndedIterator for SplitInclusive<'a, P>
impl<'a, P: Pattern> FusedIterator for SplitInclusive<'a, P>
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/iter.rs#L1296).
