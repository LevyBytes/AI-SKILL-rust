# `std::str::SplitAsciiWhitespace` struct

```rust
pub struct SplitAsciiWhitespace<'a> { /* private fields */ }
```

`std::str::SplitAsciiWhitespace`, also `core::str::SplitAsciiWhitespace`. Stable since 1.34.0.

An iterator over the non-ASCII-whitespace substrings of a string,
separated by any amount of ASCII whitespace.

This struct is created by the [`split_ascii_whitespace`](../primitive-types/str-type/splitting/split-ascii-whitespace.md) method on [`str`](../primitive-types/str-type/str-type.md).
See its documentation for more.

## `remainder`

```rust
#[must_use]
pub fn remainder(&self) -> Option<&'a str>
```

`impl<'a> SplitAsciiWhitespace<'a>`. Nightly-only: `str_split_whitespace_remainder`.

Returns remainder of the split string.

If the iterator is empty, returns `None`.

### Examples

```rust
#![feature(str_split_whitespace_remainder)]

let mut split = "Mary had a little lamb".split_ascii_whitespace();
assert_eq!(split.remainder(), Some("Mary had a little lamb"));

split.next();
assert_eq!(split.remainder(), Some("had a little lamb"));

split.by_ref().for_each(drop);
assert_eq!(split.remainder(), None);
```

## Trait implementations

```rust
impl<'a> Clone for SplitAsciiWhitespace<'a>
impl<'a> Debug for SplitAsciiWhitespace<'a>
impl<'a> Iterator for SplitAsciiWhitespace<'a>
impl<'a> DoubleEndedIterator for SplitAsciiWhitespace<'a>
impl FusedIterator for SplitAsciiWhitespace<'_>
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/iter.rs#L1281).
