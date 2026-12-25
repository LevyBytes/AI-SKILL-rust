# `std::str::Split` and `RSplit` structs

## `RSplit` struct

```rust
pub struct RSplit<'a, P: Pattern>(/* private fields */);
```

`std::str::RSplit`, also `core::str::RSplit`. Stable since 1.0.0.

Created with the method [`rsplit`](../primitive-types/str-type/splitting/rsplit.md).

### `remainder`

```rust
pub fn remainder(&self) -> Option<&'a str>
```

`impl<'a, P: Pattern> RSplit<'a, P>`. Nightly-only: `str_split_remainder`.

Returns remainder of the split string.

If the iterator is empty, returns `None`.

#### Examples

```rust
#![feature(str_split_remainder)]
let mut split = "Mary had a little lamb".rsplit(' ');
assert_eq!(split.remainder(), Some("Mary had a little lamb"));
split.next();
assert_eq!(split.remainder(), Some("Mary had a little"));
split.by_ref().for_each(drop);
assert_eq!(split.remainder(), None);
```

### Trait implementations

```rust
impl<'a, P> Debug for RSplit<'a, P> where P: Pattern<Searcher<'a>: Debug>
impl<'a, P> Iterator for RSplit<'a, P> where P: Pattern<Searcher<'a>: ReverseSearcher<'a>>
impl<'a, P> Clone for RSplit<'a, P> where P: Pattern<Searcher<'a>: Clone>
impl<'a, P> FusedIterator for RSplit<'a, P> where P: Pattern<Searcher<'a>: ReverseSearcher<'a>>
impl<'a, P> DoubleEndedIterator for RSplit<'a, P> where P: Pattern<Searcher<'a>: DoubleEndedSearcher<'a>>
```

## `Split` struct

```rust
pub struct Split<'a, P: Pattern>(/* private fields */);
```

`std::str::Split`, also `core::str::Split`. Stable since 1.0.0.

Created with the method [`split`](../primitive-types/str-type/splitting/split.md).

### `remainder`

```rust
pub fn remainder(&self) -> Option<&'a str>
```

`impl<'a, P: Pattern> Split<'a, P>`. Nightly-only: `str_split_remainder`.

Returns remainder of the split string.

If the iterator is empty, returns `None`.

#### Examples

```rust
#![feature(str_split_remainder)]
let mut split = "Mary had a little lamb".split(' ');
assert_eq!(split.remainder(), Some("Mary had a little lamb"));
split.next();
assert_eq!(split.remainder(), Some("had a little lamb"));
split.by_ref().for_each(drop);
assert_eq!(split.remainder(), None);
```

### Trait implementations

```rust
impl<'a, P> Debug for Split<'a, P> where P: Pattern<Searcher<'a>: Debug>
impl<'a, P: Pattern> Iterator for Split<'a, P>
impl<'a, P> Clone for Split<'a, P> where P: Pattern<Searcher<'a>: Clone>
impl<'a, P: Pattern> FusedIterator for Split<'a, P>
impl<'a, P> DoubleEndedIterator for Split<'a, P> where P: Pattern<Searcher<'a>: DoubleEndedSearcher<'a>>
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/iter.rs#L786).
