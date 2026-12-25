# `std::str::SplitTerminator` and `RSplitTerminator` structs

## `RSplitTerminator` struct

```rust
pub struct RSplitTerminator<'a, P: Pattern>(/* private fields */);
```

`std::str::RSplitTerminator`, also `core::str::RSplitTerminator`. Stable since 1.0.0.

Created with the method [`rsplit_terminator`](../primitive-types/str-type/splitting/split-terminator-and-rsplit-terminator.md#rsplit_terminator).

### `remainder`

```rust
pub fn remainder(&self) -> Option<&'a str>
```

`impl<'a, P: Pattern> RSplitTerminator<'a, P>`. Nightly-only: `str_split_remainder`.

Returns remainder of the split string.

If the iterator is empty, returns `None`.

#### Examples

```rust
#![feature(str_split_remainder)]
let mut split = "A..B..".rsplit_terminator('.');
assert_eq!(split.remainder(), Some("A..B.."));
split.next();
assert_eq!(split.remainder(), Some("A..B"));
split.by_ref().for_each(drop);
assert_eq!(split.remainder(), None);
```

### Trait implementations

```rust
impl<'a, P> Debug for RSplitTerminator<'a, P> where P: Pattern<Searcher<'a>: Debug>
impl<'a, P> Iterator for RSplitTerminator<'a, P> where P: Pattern<Searcher<'a>: ReverseSearcher<'a>>
impl<'a, P> Clone for RSplitTerminator<'a, P> where P: Pattern<Searcher<'a>: Clone>
impl<'a, P> FusedIterator for RSplitTerminator<'a, P> where P: Pattern<Searcher<'a>: ReverseSearcher<'a>>
impl<'a, P> DoubleEndedIterator for RSplitTerminator<'a, P> where P: Pattern<Searcher<'a>: DoubleEndedSearcher<'a>>
```

## `SplitTerminator` struct

```rust
pub struct SplitTerminator<'a, P: Pattern>(/* private fields */);
```

`std::str::SplitTerminator`, also `core::str::SplitTerminator`. Stable since 1.0.0.

Created with the method [`split_terminator`](../primitive-types/str-type/splitting/split-terminator-and-rsplit-terminator.md#split_terminator).

### `remainder`

```rust
pub fn remainder(&self) -> Option<&'a str>
```

`impl<'a, P: Pattern> SplitTerminator<'a, P>`. Nightly-only: `str_split_remainder`.

Returns remainder of the split string.

If the iterator is empty, returns `None`.

#### Examples

```rust
#![feature(str_split_remainder)]
let mut split = "A..B..".split_terminator('.');
assert_eq!(split.remainder(), Some("A..B.."));
split.next();
assert_eq!(split.remainder(), Some(".B.."));
split.by_ref().for_each(drop);
assert_eq!(split.remainder(), None);
```

### Trait implementations

```rust
impl<'a, P> Debug for SplitTerminator<'a, P> where P: Pattern<Searcher<'a>: Debug>
impl<'a, P: Pattern> Iterator for SplitTerminator<'a, P>
impl<'a, P> Clone for SplitTerminator<'a, P> where P: Pattern<Searcher<'a>: Clone>
impl<'a, P: Pattern> FusedIterator for SplitTerminator<'a, P>
impl<'a, P> DoubleEndedIterator for SplitTerminator<'a, P> where P: Pattern<Searcher<'a>: DoubleEndedSearcher<'a>>
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/iter.rs#L850).
