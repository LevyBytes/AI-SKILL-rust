# `std::str::SplitN` and `RSplitN` structs

## `RSplitN` struct

```rust
pub struct RSplitN<'a, P: Pattern>(/* private fields */);
```

`std::str::RSplitN`, also `core::str::RSplitN`. Stable since 1.0.0.

Created with the method [`rsplitn`](../primitive-types/str-type/splitting/rsplitn.md).

### `remainder`

```rust
pub fn remainder(&self) -> Option<&'a str>
```

`impl<'a, P: Pattern> RSplitN<'a, P>`. Nightly-only: `str_split_remainder`.

Returns remainder of the split string.

If the iterator is empty, returns `None`.

#### Examples

```rust
#![feature(str_split_remainder)]
let mut split = "Mary had a little lamb".rsplitn(3, ' ');
assert_eq!(split.remainder(), Some("Mary had a little lamb"));
split.next();
assert_eq!(split.remainder(), Some("Mary had a little"));
split.by_ref().for_each(drop);
assert_eq!(split.remainder(), None);
```

### Trait implementations

```rust
impl<'a, P> Debug for RSplitN<'a, P> where P: Pattern<Searcher<'a>: Debug>
impl<'a, P> Iterator for RSplitN<'a, P> where P: Pattern<Searcher<'a>: ReverseSearcher<'a>>
impl<'a, P> Clone for RSplitN<'a, P> where P: Pattern<Searcher<'a>: Clone>
impl<'a, P> FusedIterator for RSplitN<'a, P> where P: Pattern<Searcher<'a>: ReverseSearcher<'a>>
```

## `SplitN` struct

```rust
pub struct SplitN<'a, P: Pattern>(/* private fields */);
```

`std::str::SplitN`, also `core::str::SplitN`. Stable since 1.0.0.

Created with the method [`splitn`](../primitive-types/str-type/splitting/splitn.md).

### `remainder`

```rust
pub fn remainder(&self) -> Option<&'a str>
```

`impl<'a, P: Pattern> SplitN<'a, P>`. Nightly-only: `str_split_remainder`.

Returns remainder of the split string.

If the iterator is empty, returns `None`.

#### Examples

```rust
#![feature(str_split_remainder)]
let mut split = "Mary had a little lamb".splitn(3, ' ');
assert_eq!(split.remainder(), Some("Mary had a little lamb"));
split.next();
assert_eq!(split.remainder(), Some("had a little lamb"));
split.by_ref().for_each(drop);
assert_eq!(split.remainder(), None);
```

### Trait implementations

```rust
impl<'a, P> Debug for SplitN<'a, P> where P: Pattern<Searcher<'a>: Debug>
impl<'a, P: Pattern> Iterator for SplitN<'a, P>
impl<'a, P> Clone for SplitN<'a, P> where P: Pattern<Searcher<'a>: Clone>
impl<'a, P: Pattern> FusedIterator for SplitN<'a, P>
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/iter.rs#L977).
